import json, os, sys
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
HOST = "taiwan-address-to-english-translator-postal-code.p.rapidapi.com"
SAMPLE = "台北市大安區金山南路二段55號"
URL = f"https://{HOST}/v1/translate?" + urlencode({"address": SAMPLE, "country": "true", "style": "post", "include_village": "false"})
FIXTURE = Path(__file__).parent / "fixtures/documented-example.json"
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None
def review(body):
    if not isinstance(body, dict):
        return "NEEDS_REVIEW"
    c = body.get("components")
    z = c.get("zip3") if isinstance(c, dict) else None
    if not isinstance(body.get("english"), str) or not body["english"].strip():
        return "NEEDS_REVIEW"
    if not isinstance(z, str) or len(z) != 3 or not z.isascii() or not z.isdigit():
        return "NEEDS_REVIEW"
    if body.get("warnings") != [] or body.get("unparsed") != "":
        return "NEEDS_REVIEW"
    return "READY_FOR_HUMAN_REVIEW"
def translate(live=False, opener=None, key=None):
    if not live:
        return json.loads(FIXTURE.read_text(encoding="utf-8"))
    if not key:
        raise ValueError("RAPIDAPI_KEY required")
    opener = opener or build_opener(NoRedirect())
    req = Request(URL, headers={"X-RapidAPI-Key": key, "X-RapidAPI-Host": HOST})
    with opener.open(req, timeout=15) as response:
        if not 200 <= response.status < 300:
            raise ValueError("HTTP response unsuccessful")
        return json.loads(response.read(1_000_001).decode("utf-8"))
def main():
    args = sys.argv[1:]
    if args not in ([], ["--live"]):
        print("Usage: translate.py [--live]", file=sys.stderr)
        return 2
    try:
        result = translate(bool(args), key=os.environ.get("RAPIDAPI_KEY"))
        print(json.dumps({"mode":"live" if args else "documented_fixture","review":review(result),"response":result},ensure_ascii=False,indent=2))
        return 0 if review(result) == "READY_FOR_HUMAN_REVIEW" else 1
    except HTTPError as e:
        print(f"HTTP {e.code}; stop and inspect quota/credentials.",file=sys.stderr)
    except Exception:
        print("Request or fixture failed; stop and inspect configuration. No retry was attempted.",file=sys.stderr)
    return 1
if __name__ == "__main__":
    sys.exit(main())
