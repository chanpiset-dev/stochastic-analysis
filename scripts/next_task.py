"""Read-only dependency scheduler. A task is not complete merely because selected."""
import json
from pathlib import Path
ledger=json.loads((Path(__file__).resolve().parents[1]/"tasks/textbook.json").read_text())
tasks=ledger["tasks"]
done={t["id"] for t in tasks if t["status"]=="complete"}
ready=[t for t in tasks if t["status"] in ("pending","ready","running") and set(t["depends"])<=done]
# Prefer integrated milestones as soon as eligible.
ready.sort(key=lambda t: (not t["id"].endswith("-preview"),tasks.index(t)))
print(json.dumps({"next":ready[0] if ready else None,"ready":len(ready),"complete":len(done),"total":len(tasks),"blocked":[t["id"] for t in tasks if t["status"]=="blocked"]},indent=2))
