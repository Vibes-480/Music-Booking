"""One-off read-only look at Ronny's bookings today and tomorrow: when each was created and last changed."""
import json, os, urllib.request
from datetime import date, timedelta
cal = os.environ["CALENDAR_KEY"].strip().rstrip("/").split("/")[-1]
t = date.today()
req = urllib.request.Request(f"https://api.teamup.com/{cal}/events?startDate={t}&endDate={t + timedelta(days=1)}",
                             headers={"Teamup-Token": os.environ["TEAMUP_KEY"].strip()})
ev = json.loads(urllib.request.urlopen(req, timeout=30).read())["events"]
for e in sorted(ev, key=lambda e: e["start_dt"]):
    if (e.get("title") or "").strip().lower() == "ronny":
        print("BOOKING", e["start_dt"], "->", e["end_dt"][11:16], "| created", e.get("creation_dt"), "| last changed", e.get("update_dt"), "| who field set:", bool((e.get("who") or "").strip()))
print("done")
