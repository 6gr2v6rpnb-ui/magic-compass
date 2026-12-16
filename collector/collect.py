"""待ち時間の定点収集（ThemeParks.wiki API）。
15分ごとに実行し <出力先>/YYYY-MM.csv に追記する（--out で出力先を指定。既定は data/history）。標準ライブラリのみ。
列: ts_utc,park,entity_id,name,status,standby_min,dpa_state,dpa_price
"""
import csv, json, pathlib, sys, urllib.request, datetime as dt

PARKS = {"TDL": "3cc919f1-d16d-43e0-8c3f-1dd269bd1a42", "TDS": "67b290d5-3478-4f23-b601-2f8fb71ba803"}
OUT = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else pathlib.Path(__file__).resolve().parent.parent / "data" / "history"
UA = {"User-Agent": "magic-compass-collector/0.1"}

def fetch(pid):
    req = urllib.request.Request(f"https://api.themeparks.wiki/v1/entity/{pid}/live", headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["liveData"]

def main():
    now = dt.datetime.now(dt.timezone.utc).replace(second=0, microsecond=0)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{now:%Y-%m}.csv"
    new = not path.exists()
    rows, failed = [], []
    for park, pid in PARKS.items():
        try:
            for x in fetch(pid):
                if x.get("entityType") != "ATTRACTION":
                    continue
                q = x.get("queue") or {}
                prt = q.get("PAID_RETURN_TIME") or {}
                rows.append([now.isoformat(), park, x["id"], x["name"], x.get("status"),
                             (q.get("STANDBY") or {}).get("waitTime"), prt.get("state"),
                             (prt.get("price") or {}).get("amount")])
        except Exception as e:  # 片方の失敗でもう片方を止めない
            failed.append(f"{park}: {e}")
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["ts_utc", "park", "entity_id", "name", "status", "standby_min", "dpa_state", "dpa_price"])
        w.writerows(rows)
    print(f"{len(rows)} rows -> {path.name}", *failed, sep="\n")
    return 1 if failed and not rows else 0

if __name__ == "__main__":
    sys.exit(main())
