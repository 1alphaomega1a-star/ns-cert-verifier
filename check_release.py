import urllib.request, json, sys, hashlib, os
from datetime import datetime

REPO = "tristanbuckmaster/navier-stokes"
HASH = "3f7a335b84b6c7631742cacc5343dfcd11cf72f5221ff79b2b9268790b4b22c5"

def api(path):
    try:
        return json.loads(urllib.request.urlopen(
            f"https://api.github.com/repos/{REPO}/{path}", timeout=15
        ).read())
    except Exception as e:
        print(f"  error fetching {path}: {e}")
        return None

print(f"== Release check {datetime.now().isoformat(timespec='seconds')} ==")

# 1. Any new releases?
rel = api("releases")
if rel is not None:
    if not rel:
        print("  releases: none")
    for r in rel:
        print(f"  release: {r.get('tag_name')}  assets={len(r.get('assets',[]))}")
        for a in r.get("assets", []):
            print(f"    asset: {a.get('name')}  size={a.get('size')}  url={a.get('browser_download_url')}")

# 2. Any commits in the last 7 days?
commits = api("commits?since=" + datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ").replace(":","%3A") + "&per_page=10")
if commits is not None:
    if not commits:
        print("  commits in last 7 days: none")
    for c in commits:
        print(f"  commit: {c['sha'][:8]}  {c['commit']['message'].splitlines()[0][:60]}")

# 3. Is a local certificate.json present and does it match?
if os.path.exists("certificate.json"):
    h = hashlib.sha256(open("certificate.json","rb").read()).hexdigest()
    if h == HASH:
        print("  LOCAL CERTIFICATE: hash matches published value. RUN FULL VERIFY.")
    else:
        print(f"  LOCAL CERTIFICATE: hash mismatch ({h[:16]}...)")
else:
    print("  LOCAL CERTIFICATE: not present")
