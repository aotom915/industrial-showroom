"""Check a continuous camera move, with only the tests chosen for this shot."""
import argparse
import json
import math
import sys
from pathlib import Path


def number(value, name):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f'{name} 缺失或不是有限数值')
    return value


def vector(frame, key, count):
    items = frame.get(key)
    if not isinstance(items, list) or len(items) != count:
        raise ValueError(f'{frame["time"]} 秒缺少长度为 {count} 的 {key}')
    return [number(v, key) for v in items]


def audit(data, opt):
    if not isinstance(data, list) or not data:
        raise ValueError('需要非空的逐帧 JSON 数组')
    last = -math.inf
    frames = []
    for f in data:
        if not isinstance(f, dict):
            raise ValueError('每帧应为一个对象')
        t = number(f.get('time'), 'time')
        if t <= last:
            raise ValueError(f'{t} 秒未按时间递增，跳转或剪切请分段检查')
        last = t
        if (opt.start is None or t >= opt.start) and (opt.end is None or t <= opt.end):
            frames.append(f)
    if len(frames) < 2:
        raise ValueError('所选时间内至少需要两帧')
    issues = {}
    values = {}

    def note(key, t):
        item = issues.setdefault(key, {'first': t, 'last': t, 'count': 0})
        item['last'] = t
        item['count'] += 1

    def measure(key, x):
        small, large = values.get(key, [x, x])
        values[key] = [min(small, x), max(large, x)]

    prev = anchor = None
    peak = -math.inf
    initial = None
    for f in frames:
        t = f['time']
        if prev is not None:
            measure('采样步长（秒）', t - prev)
        prev = t
        if opt.retreat:
            d = number(f.get('range'), 'range')
            if d <= 0:
                raise ValueError('range 须大于零')
            if initial is None:
                initial = d
            if peak - d > opt.epsilon:
                note('相机与主体距离回缩', t)
            peak = max(peak, d)
            measure('主体距离', d)
        if opt.margin is not None or opt.center_x is not None:
            l, u, r, b = vector(f, 'bounds', 4)
            if r <= l or b <= u:
                raise ValueError(f'{t} 秒包围框坐标有误')
            x = (l + r) / 2
            margin = min(l, u, 1 - r, 1 - b)
            measure('主体横向中心', x)
            measure('主体占宽', r - l)
            measure('最小留边', margin)
            if opt.margin is not None and margin < opt.margin - 1e-9:
                note('超出所选安全区', t)
            if opt.center_x is not None and abs(x - 0.5) > opt.center_x + 1e-9:
                note('主体横向偏离', t)
        if opt.shadows:
            coverage = number(f.get('shadow'), 'shadow')
            if coverage < 0:
                raise ValueError('shadow 须非负')
            measure('投影包络', coverage)
            if coverage > 1 + 1e-7:
                note('光源范围不足', t)
        if opt.max_hold is not None:
            eye = vector(f, 'eye', 3)
            if anchor is None or math.dist(eye, anchor[1]) > opt.epsilon:
                anchor = (t, eye)
            hold = t - anchor[0]
            measure('机位无平移（秒）', hold)
            if hold > opt.max_hold + 1e-9:
                note('核查机位停留或原地摇摄', t)
    if opt.retreat and d - initial <= opt.epsilon:
        note('没有可测的拉远', frames[-1]['time'])
    return {'frames': len(frames), 'interval': [frames[0]['time'], frames[-1]['time']],
            'min_max': {k: [round(n, 6) for n in v] for k, v in values.items()},
            'review': issues}


def main():
    p = argparse.ArgumentParser(description='检查连续镜头的采样值，未选择的项目不判断。')
    p.add_argument('file', type=Path, help='逐帧 JSON 数组，time 为递增的秒数')
    p.add_argument('--start', type=float, help='起点秒数，含该帧')
    p.add_argument('--end', type=float, help='终点秒数，含该帧')
    p.add_argument('--retreat', action='store_true', help='主体距离 range 递增，无意外回推')
    p.add_argument('--center-x', type=float, help='横向中心允许偏移，占屏幕宽度的比例')
    p.add_argument('--margin', type=float, help='主体四周最小留边，0 代表允许贴边')
    p.add_argument('--max-hold', type=float, help='允许机位不平移的最长秒数')
    p.add_argument('--shadows', action='store_true', help='光源裁剪范围应包含投影包络')
    p.add_argument('--epsilon', type=float, default=1e-5, help='距离与平移的场景单位容差')
    opt = p.parse_args()
    if not (opt.retreat or opt.shadows or any(v is not None for v in (opt.center_x, opt.margin, opt.max_hold))):
        p.error('请指定本镜头实际需要的检查，见 --help')
    for k, v in vars(opt).items():
        if type(v) is float and (not math.isfinite(v) or (k not in ('start','end') and v < 0)):
            p.error('无效参数 ' + k)
    if any(v is not None and v > .5 for v in (opt.center_x, opt.margin)):
        p.error('横向偏移和留边请使用 0 到 0.5 的比例值')
    try:
        report = audit(json.loads(opt.file.read_text(encoding='utf-8-sig')), opt)
    except (ValueError, OSError, OverflowError) as exc:
        p.error(str(exc))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report['review']))


if __name__ == '__main__':
    sys.exit(main())
