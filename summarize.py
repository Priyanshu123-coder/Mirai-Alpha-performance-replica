import glob
import json

header = ("file,requested_url,fetch_time,lighthouse_version,"
          "mode,score,lcp_ms,tbt_ms,cls,fcp_ms,si_ms")
print(header)

for path in sorted(glob.glob("runs/*.json")):
    with open(path, encoding="utf-8") as f:
        r = json.load(f)
    a = r.get("audits", {})
    config = r.get("configSettings", {})
    mode = config.get("emulatedFormFactor") or config.get("formFactor", "")
    score = r.get("categories", {}).get("performance", {}).get("score", "")
    row = [
        path.replace("\\", "/"),
        r.get("requestedUrl", ""),
        r.get("fetchTime", ""),
        r.get("lighthouseVersion", ""),
        mode,
        score,
        a.get("largest-contentful-paint", {}).get("numericValue", ""),
        a.get("total-blocking-time", {}).get("numericValue", ""),
        a.get("cumulative-layout-shift", {}).get("numericValue", ""),
        a.get("first-contentful-paint", {}).get("numericValue", ""),
        a.get("speed-index", {}).get("numericValue", ""),
    ]
    print(",".join(str(x) for x in row))
