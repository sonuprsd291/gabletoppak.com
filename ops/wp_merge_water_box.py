"""One-off: move the stronger text of WP post 6575 into post 5571, then set 6575 to Draft.
Keeps 5571's URL, date, post title and SEO title. Saves both posts' raw JSON first (artifact) for rollback."""
import base64, json, os, sys, urllib.request, urllib.error

BASE = "https://gabletoppak.com/wp-json"
SRC, DST = 6575, 5571
SRC_URL = "https://gabletoppak.com/the-future-of-eco-friendly-hydration-with-water-in-a-sustainable-box/"
DST_URL = "https://gabletoppak.com/water-in-a-sustainable-box-the-future-of-eco-friendly-hydration/"
DESC = ("Water in a sustainable box, packed in a Gable Top Pak: a paper-based carton that replaces "
        "plastic bottles. See what it is made of and how to brand it.")
auth = base64.b64encode(f"{os.environ['WP_USER']}:{os.environ['WP_APP_PASSWORD']}".encode()).decode()
H = {"Authorization": f"Basic {auth}", "Content-Type": "application/json", "User-Agent": "gtp-ops"}

def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method, headers=H,
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()[:500]

s, me = call("GET", "/wp/v2/users/me?context=edit")
if s != 200: sys.exit(f"Auth check failed ({s}): {me}. Nothing changed.")
print("Authenticated as user id", me.get("id"))

s, src = call("GET", f"/wp/v2/posts/{SRC}?context=edit")
s2, dst = call("GET", f"/wp/v2/posts/{DST}?context=edit")
if s != 200 or s2 != 200: sys.exit(f"Could not read posts ({s}, {s2}). Nothing changed.")
os.makedirs("backup", exist_ok=True)
json.dump(src, open("backup/post-6575.json", "w"), indent=1)
json.dump(dst, open("backup/post-5571.json", "w"), indent=1)
print("Backed up both posts.", "src status:", src["status"], "dst status:", dst["status"])

content = src["content"]["raw"].replace(SRC_URL, DST_URL)
if len(content.split()) < 800: sys.exit("Source content looks too short; stopping. Nothing changed.")
s, r = call("POST", f"/wp/v2/posts/{DST}", {"content": content, "excerpt": src["excerpt"]["raw"]})
if s != 200: sys.exit(f"Update of {DST} failed ({s}): {r}. Nothing changed.")
print("Post", DST, "content updated; modified", r.get("modified"))

s, r = call("POST", "/rankmath/v1/updateMeta",
            {"objectType": "post", "objectID": DST, "meta": {"rank_math_description": DESC}})
print("Rank Math description update:", s, str(r)[:200])

s, r = call("POST", f"/wp/v2/posts/{SRC}", {"status": "draft"})
if s != 200: sys.exit(f"Content moved, but drafting {SRC} failed ({s}): {r}")
print("Post", SRC, "set to", r.get("status"))
