#!/usr/bin/env python3
"""Upload to the channel with the official YouTube Data API.

youtube.py signin-start          print the page and code the owner enters to allow uploads
youtube.py signin-finish         wait for the owner's approval and store the sign-in, encrypted
youtube.py whoami                show which channel the sign-in belongs to
youtube.py upload post.json      upload one video from plan.py (scheduled or private), print its id
youtube.py scheduled             list upcoming and recent uploads as JSON, for plan.py
youtube.py delete VIDEO_ID       delete one video (only when the owner asks)

Needs YOUTUBE_CLIENT_ID and YOUTUBE_CLIENT_SECRET (an OAuth client of type "TVs and Limited Input devices").
The sign-in is encrypted with the client secret, so the stored file is useless without it.
"""
import base64, hashlib, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from cryptography.fernet import Fernet
from common import config

SCOPE = "https://www.googleapis.com/auth/youtube"
API = os.environ.get("YOUTUBE_API_BASE", "https://www.googleapis.com")
OAUTH = os.environ.get("YOUTUBE_OAUTH_BASE", "https://oauth2.googleapis.com")
PENDING = "/tmp/youtube-device-code.json"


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
    s, _, b = form("/device/code", client_id=env("YOUTUBE_CLIENT_ID"), scope=SCOPE)
    if s != 200:
        sys.exit(f"Google refused to start the sign-in: {b}")
    b["until"] = time.time() + b["expires_in"]
    with open(os.open(PENDING, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
        json.dump(b, f)
    print(f"Open {b['verification_url']} and enter {b['user_code']} (valid {b['expires_in'] // 60} minutes)")


def signin_finish():
    p = json.load(open(PENDING)); wait = p["interval"]; stop = min(p["until"], time.time() + 540)
    while time.time() < stop:
        s, _, b = form("/token", client_id=env("YOUTUBE_CLIENT_ID"), client_secret=env("YOUTUBE_CLIENT_SECRET"), device_code=p["device_code"],
                       grant_type="urn:ietf:params:oauth:grant-type:device_code")
        if s == 200:
            path = config()["youtube_signin"]; os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as f:
                f.write(box().encrypt(b["refresh_token"].encode()))
            os.remove(PENDING); print("Signed in."); return whoami()
        if b.get("error") not in ("authorization_pending", "slow_down"):
            sys.exit(f"sign-in failed: {b.get('error')}")
        wait += 5 * (b["error"] == "slow_down"); time.sleep(wait)
    sys.exit("not approved yet; run signin-finish again, or signin-start if the code has expired")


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
    print("Channel:", ids)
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


def delete(vid):
    s, _, b = call(f"{API}/youtube/v3/videos?id={vid}", headers=auth(), method="DELETE")
    print("deleted" if s == 204 else f"error {s}: {b.get('error')}")


if __name__ == "__main__":
    a = sys.argv[1:]
    {"signin-start": signin_start, "signin-finish": signin_finish, "whoami": whoami, "scheduled": scheduled,
     "upload": lambda: upload(json.load(open(a[1]))), "delete": lambda: delete(a[1])}[a[0]]()
