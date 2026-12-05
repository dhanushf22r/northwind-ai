# Concept 5: your Vercel page reads Supabase through a REST API with the PUBLIC (anon/publishable) key.
# RLS decides what that key may do. Reads are allowed; deletes are blocked by your policy.
# Setup: .env in the repo root with SUPABASE_URL=... and SUPABASE_ANON_KEY=...
# PREDICT FIRST: how many tickets come back with limit=3? What would a DELETE return?
import json, os, urllib.request

def load_env(path=".env"):
    for line in open(path):
        if "=" in line and not line.startswith("#"):
            k, v = line.strip().split("=", 1)
            os.environ.setdefault(k, v)

load_env()
url = os.environ["SUPABASE_URL"] + "/rest/v1/tickets?select=id,category,urgency&limit=3"
key = os.environ["SUPABASE_ANON_KEY"]
req = urllib.request.Request(url, headers={"apikey": key, "Authorization": f"Bearer {key}"})
with urllib.request.urlopen(req) as r:
    print(json.dumps(json.loads(r.read()), indent=2))

# CHANGE ONE THING: rename your env variables if they differ (Week 1 bug: name mismatch!).
