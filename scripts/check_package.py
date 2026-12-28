"""Check one-file HTML delivery against the selected master without extracting."""
from pathlib import Path
import argparse, hashlib, zipfile

def digest(stream):
    h = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        h.update(block)
    return h.digest()

def check(master, archive):
    with zipfile.ZipFile(archive) as z:
        pages = [i for i in z.infolist() if Path(i.filename).suffix.lower() in ('.html', '.htm') and not i.is_dir()]
        if len(pages) != 1:
            raise ValueError('预期一个 HTML，实际找到 %d 个' % len(pages))
        if z.testzip():
            raise ValueError('ZIP 完整性检查失败')
        with open(master, 'rb') as src, z.open(pages[0]) as dst:
            if not pages[0].file_size or digest(src) != digest(dst):
                raise ValueError('网页为空或与指定版本不一致')
        print('ZIP 完整，网页与选定版本一致', pages[0].filename)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('master')
    parser.add_argument('archive')
    args = parser.parse_args()
    try:
        check(args.master, args.archive)
    except (ValueError, OSError, zipfile.BadZipFile, RuntimeError) as exc:
        parser.error(str(exc))
