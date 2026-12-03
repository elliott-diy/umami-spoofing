import argparse
import re
import requests

parser = argparse.ArgumentParser()
parser.add_argument("--hostname", required=True)
parser.add_argument("--site-id")
parser.add_argument("--url", default="/fake-path-that-does-not-exist")
parser.add_argument("--title", default="Umami Spoofing")
parser.add_argument("--ip", default="175.45.176.1")
parser.add_argument("--referrer", default="https://www.cia.gov/")
parser.add_argument("--os", default="MS-DOS")
parser.add_argument("--browser", default="ie")
parser.add_argument("--device", default="refrigerator")
parser.add_argument("--screen", default="1x1")
parser.add_argument("--language", default="en-US")
parser.add_argument("--user-agent", default="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:160.0) Gecko/20100101 Firefox/160.0")
parser.add_argument("--timeout", type=float, default=10)
parser.add_argument("--endpoint", default="https://gateway.umami.is/api/send")
args = parser.parse_args()

site_id = args.site_id
if not site_id:
    try:
        html = requests.get(f"https://{args.hostname}/", headers={"User-Agent": args.user_agent}, timeout=args.timeout).text
        # bit of a crap shoot for regex but sorta works
        match = re.search(r"""data-website-id\s*=\s*["']([0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12})["']""", html, re.I)
        site_id = match.group(1) if match else None
    except requests.RequestException:
        pass

if not site_id:
    site_id = input("Website ID: ").strip()
    if not site_id:
        parser.error("a website ID is required")

payload = {
    "website": site_id,
    "hostname": args.hostname,
    "url": args.url,
    "title": args.title,
    "ip": args.ip,
    "referrer": args.referrer,
    "os": args.os,
    "browser": args.browser,
    "device": args.device,
    "screen": args.screen,
    "language": args.language,

}


r = requests.post(args.endpoint, json={"type": "event", "payload": payload}, headers={"User-Agent": args.user_agent}, timeout=args.timeout)
if r.status_code == 200:
    if r.json().get("beep") == "boop":
        print("Bot check triggered, event not sent")
    else:
        print("Event sent successfully")
else:
    print(f"Failed to send event: {r.status_code} {r.text}")
