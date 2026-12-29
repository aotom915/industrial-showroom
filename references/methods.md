# 能力选择与来源

以下是从公开资料独立归纳的工作方法。未引入第三方执行代码、远程指令或自动安装器。未安装扩展也可照此执行。每个项目分别记录参考、已试验、正式采用。

| 何时用 | 吸收的方法与实际动作 | 输出 |
|---|---|---|
| 底料全是宣传口号 | [Customer Research](https://github.com/coreyhaines31/marketingskills/blob/main/skills/customer-research/SKILL.md) 区分原始反馈与解读。给每个卖点找一个可能推翻它的工况 | 买家问题、证据、结论边界 |
| 镜头只围着机械转 | [Cinematic Director](https://github.com/cajias/agentic-video-skills/blob/master/plugins/cinematic-director/skills/cinematic-director/SKILL.md) 把调度拆成叙事节拍。拍前写起幅、变化、落幅及新增信息 | 每次移动有一个可检查的发现 |
| 产品导览像功能清单 | [Sales Demo Builder](https://github.com/OneWave-AI/claude-skills/blob/main/hyperframes-sales-demo-builder/SKILL.md) 从客户正在完成的任务倒推演示顺序。让客户自己切换工况，比较差别 | 一条短导览和可自由进入的支路 |
| 画面与操作争抢注意力 | [Impeccable](https://github.com/pbakaus/impeccable) 先排视觉层级问题，再独立测可读性、键盘和窄屏。删掉一组面板后重走任务 | 修改前后同机位对比 |
| 动画显得拖沓 | [Emil Kowalski](https://github.com/emilkowalski/skills) 分开首次叙事与高频反馈。反复点、半途返回、快速滑动，检查动画能否中断及状态是否一致 | 连续操作录屏和减少动画版本 |
| 实时画面卡顿 | [Three.js Skills](https://github.com/cesartevisual/threejs-skills) 分开检查资产、着色器、绘制开销和销毁。先确认实际瓶颈，再决定实例化或预渲染 | 目标硬件上的前后对照，未测不报帧率 |

## 资产和工具
先找客户已授权 CAD、制造商外形图与同配置照片，再查 [Sketchfab](https://sketchfab.com/)、[SketchUp 3D Warehouse](https://3dwarehouse.sketchup.com/) 或 [SimReady](https://huggingface.co/datasets/nvidia/simready-assets)。逐项确认单位、坐标、尺寸、贴图、可编辑性、署名与再分发权限，公开预览不等于可打包。规则机械件可用 [Manifold](https://github.com/elalish/manifold) 做布尔与孔阵列，精确参数化零件可先小样测试 [build123d](https://github.com/build123d/build123d)，用 Three.js 装配，按转轴和运动范围验收。
外部案例先同机位做小样，保留已有版本。视觉提升、真实动作、运行成本和授权均合格才纳入正式包。按需用已有的 film-demo-script-builder 排镜，video-understanding 核动作，pdf 核画册；生成音乐、外部视频和云端建模先判断保密与费用权限。没有工具就如实降级。
