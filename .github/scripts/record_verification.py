"""Record a catalog verification from a GitHub issue event."""

import json
import os
import re
from pathlib import Path
from urllib.parse import unquote


event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
issue = event["issue"]
match = re.search(r"<!-- bless-catalog-verified:([^\s<>]+) -->", issue.get("body") or "")
if not issue["title"].startswith("[Проверено] ") or not match:
    raise SystemExit("Not a catalog verification issue")

key = unquote(match.group(1))
document = Path("исследования/Ход восстановления Bless Online.html").read_text(encoding="utf-8")
records, _ = json.JSONDecoder().raw_decode(document.split("const records=", 1)[1])
known = {
    f"{record['id']}|{record['title']}|{record.get('ref') or ''}|{record.get('url') or ''}"
    for record in records
}
if key not in known:
    raise SystemExit("Catalog record was not found")

path = Path("verification.json")
saved = json.loads(path.read_text(encoding="utf-8"))
entries = saved.setdefault(key, [])
if any(entry["issue"] == issue["number"] for entry in entries):
    raise SystemExit("This issue has already been recorded")
entries.append(
    {
        "login": issue["user"]["login"],
        "user_id": issue["user"]["id"],
        "at": issue["created_at"],
        "url": issue["html_url"],
        "issue": issue["number"],
    }
)
path.write_text(json.dumps(saved, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
