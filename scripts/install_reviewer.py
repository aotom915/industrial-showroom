"""Install only the named reviewer. Refuse to replace an unrelated role."""
from pathlib import Path
import json,tomllib
root=Path(__file__).resolve().parents[1]
out=Path.home()/'.codex/agents/huang-reviewer.toml'
mark='# managed by industrial-showroom\n'
s=mark+'name = "huang-reviewer"\ndescription = "黄导初审。独立检查工业展厅及交互提案的美术、运镜、界面和价值表达，按证据复验。"\ndeveloper_instructions = '+json.dumps((root/'references/huang-review.md').read_text(),ensure_ascii=False)+'\n'
tomllib.loads(s)
out.parent.mkdir(exist_ok=True,parents=True)
if out.is_symlink() or (out.exists() and not out.read_text().startswith(mark)):raise SystemExit('同名角色已存在，未覆盖')
out.write_text(s)
print(out)
