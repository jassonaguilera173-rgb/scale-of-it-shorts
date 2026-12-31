#!/usr/bin/env python3
"""Upload to the channel with the official YouTube Data API.

youtube.py signin-start          print the Google page where the owner allows uploads
youtube.py signin-finish URL     after approval Google sends the browser to a 127.0.0.1 page that does not load;
                                 pass that page's full address to store the sign-in, encrypted
youtube.py whoami                show which channel the sign-in belongs to
youtube.py upload post.json      upload one video from plan.py (scheduled or private), print its id
youtube.py scheduled             list upcoming and recent uploads as JSON, for plan.py

Needs YOUTUBE_CLIENT_ID and YOUTUBE_CLIENT_SECRET (a Personal mode OAuth client of type "Desktop app").
The sign-in is encrypted with the client secret, so the stored file is useless without it.
"""
import base64, hashlib, json, os, secrets, sys, time, urllib.error, urllib.parse, urllib.request
from cryptography.fernet import Fernet
from common import config

SCOPE = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly"  # upload and view, nothing else
API = os.environ.get("YOUTUBE_API_BASE", "https://www.googleapis.com")
OAUTH = os.environ.get("YOUTUBE_OAUTH_BASE", "https://oauth2.googleapis.com")
PENDING = "/tmp/youtube-signin.json"
REDIRECT = "http://127.0.0.1:8765"


def env(name):
    if not os.environ.get(name):
        sys.exit(f"{name} is not set in the environment")
    return os.environ[name].strip()


def box():
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(env("YOUTUBE_CLIENT_SECRET").encode()).digest()))


def call(url, data=None, headers=None, method=None):
    """Return (status, headers, json). Errors come back as values, never with credentials in them."""
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, data=data, headers=headers or {}, method=method), timeout=300)
    except urllib.error.HTTPError as e:
        r = e
    body = r.read()
    try:
        body = json.loads(body) if body else {}
    except ValueError:
        body = {"error": body[:300].decode("utf8", "replace")}
    return r.status, r.headers, body


def form(path, **kw):
    return call(OAUTH + path, urllib.parse.urlencode(kw).encode())


def signin_start():
    p = {"verifier": secrets.token_urlsafe(64), "state": secrets.token_urlsafe(24)}
    with open(os.open(PENDING, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
        json.dump(p, f)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(p["verifier"].encode()).digest()).rstrip(b"=").decode()
    print("https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(dict(
        client_id=env("YOUTUBE_CLIENT_ID"), redirect_uri=REDIRECT, response_type="code", scope=SCOPE, state=p["state"],
        code_challenge=challenge, code_challenge_method="S256", access_type="offline", prompt="consent")))


def signin_finish(url):
    p = json.load(open(PENDING)); q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(url).query))
    if q.get("state") != p["state"]:
        sys.exit("this address does not belong to the sign-in that was started")
    if "code" not in q:
        sys.exit(f"sign-in was not approved: {q.get('error')}")
    s, _, b = form("/token", client_id=env("YOUTUBE_CLIENT_ID"), client_secret=env("YOUTUBE_CLIENT_SECRET"), code=q["code"],
                   code_verifier=p["verifier"], redirect_uri=REDIRECT, grant_type="authorization_code")
    if s != 200:
        sys.exit(f"sign-in failed: {b.get('error')}")
    if not set(SCOPE.split()) <= set(b.get("scope", "").split()):
        sys.exit("one of the two permissions was left unticked; start the sign-in again")
    path = config()["youtube_signin"]; os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as f:
        f.write(box().encrypt(b["refresh_token"].encode()))
    os.remove(PENDING); print("Signed in."); whoami()


def auth():
    path = config()["youtube_signin"]
    if not os.path.exists(path):
        sys.exit("not signed in to YouTube: run signin-start")
    s, _, b = form("/token", client_id=env("YOUTUBE_CLIENT_ID"), client_secret=env("YOUTUBE_CLIENT_SECRET"),
                   refresh_token=box().decrypt(open(path, "rb").read()).decode(), grant_type="refresh_token")
    if s != 200:
        sys.exit(f"YouTube sign-in no longer works ({b.get('error')}): the owner must sign in again")
    return {"Authorization": "Bearer " + b["access_token"]}


def get(path, h):
    s, _, b = call(API + "/youtube/v3/" + path, headers=h)
    if s != 200:
        sys.exit(f"YouTube error {s}: {b.get('error')}")
    return b


def whoami(h=None):
    ids = [(c["id"], c["snippet"]["title"]) for c in get("channels?part=snippet&mine=true", h or auth()).get("items", [])]
    print("Channel:", ids, file=sys.stderr)
    if [i for i, _ in ids] != [config()["youtube_channel_id"]]:
        sys.exit("this sign-in is for a different channel than config.json names; nothing will be uploaded")


def upload(item):
    h = auth(); whoami(h)
    body = json.dumps(item["video"]).encode(); size = os.path.getsize(item["file"])
    s, rh, b = call(f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status&notifySubscribers={str(item['notify']).lower()}", body,
                    {**h, "Content-Type": "application/json; charset=UTF-8", "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)}, "POST")
    if s != 200:
        sys.exit(f"YouTube refused the upload ({s}): {b.get('error')}")
    url, data = rh["Location"], open(item["file"], "rb").read()
    start = 0
    for attempt in range(6):  # after a failure, ask how much arrived and send only the rest, so a video is never uploaded twice
        try:
            s, rh, b = call(url, data[start:], {"Content-Type": "video/mp4", "Content-Range": f"bytes {start}-{size - 1}/{size}"}, "PUT")
        except OSError:
            s = 0
        if s in (200, 201):
            break
        if s not in (0, 308, 500, 502, 503, 504):
            sys.exit(f"upload failed ({s}): {b.get('error')}")
        time.sleep(2 ** attempt)
        try:
            s, rh, b = call(url, b"", {"Content-Range": f"bytes */{size}"}, "PUT")
        except OSError:
            continue
        if s in (200, 201):
            break
        if s == 308:
            start = int(rh["Range"].split("-")[1]) + 1 if rh.get("Range") else 0
    if s not in (200, 201):
        sys.exit("upload did not finish; check the channel's uploads before trying again")
    print(json.dumps({"id": b["id"], "privacy": b["status"]["privacyStatus"], "publishAt": b["status"].get("publishAt"), "ai_label": b["status"].get("containsSyntheticMedia")}))


def scheduled():
    h = auth(); up = "UU" + config()["youtube_channel_id"][2:]
    ids = [i["contentDetails"]["videoId"] for i in get(f"playlistItems?part=contentDetails&maxResults=50&playlistId={up}", h)["items"]]
    out = []
    for v in get(f"videos?part=snippet,status&id={','.join(ids)}", h)["items"] if ids else []:
        st = v["status"]
        out.append({"id": v["id"], "title": v["snippet"]["title"], "status": "scheduled" if st.get("publishAt") else st["privacyStatus"],
                    "dueAt": st.get("publishAt") or v["snippet"]["publishedAt"], "upload": st["uploadStatus"], "problem": st.get("rejectionReason") or st.get("failureReason")})
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    {"signin-start": signin_start, "signin-finish": lambda: signin_finish(a[1]), "whoami": whoami, "scheduled": scheduled,
     "upload": lambda: upload(json.load(open(a[1])))}[a[0]]()
