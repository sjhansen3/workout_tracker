"""Weight trend from data/weight.csv: the number that matters is the trend, not today's reading.

    python scripts/weight.py            prints the latest trend, weekly rate and data points
    python scripts/weight.py 190.8      logs today's weigh-in (Chicago date), then prints the trend

Method. Daily scale readings swing 2–4 lb with water, salt, glycogen and food in the gut, so a single
reading says almost nothing. The trend is an exponentially weighted moving average (each day moves it 10%
of the way toward that day's reading, as in Walker's Hacker's Diet), which smooths the noise and
tolerates missed days. The weekly rate is the least-squares slope of the trend over the last 14 days,
shown only once there are at least 7 readings in that window; before then it's not meaningful.
"""
import csv, datetime as dt, os, sys

PATH = "data/weight.csv"
ALPHA = 0.1   # smoothing: 10% of each day's gap to the reading
WINDOW = 14   # days for the weekly-rate fit
MIN_POINTS = 7

def read():
    if not os.path.exists(PATH):
        return []
    return [(dt.date.fromisoformat(r["date"]), float(r["lb"])) for r in csv.DictReader(open(PATH))]

def log(lb, note=""):
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=-6))).date()  # Chicago standard time is close enough for a date
    rows = [r for r in csv.DictReader(open(PATH))] if os.path.exists(PATH) else []
    rows = [r for r in rows if r["date"] != today.isoformat()] + [{"date": today.isoformat(), "lb": f"{lb:.1f}", "note": note}]
    rows.sort(key=lambda r: r["date"])
    with open(PATH, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["date", "lb", "note"], lineterminator="\n"); w.writeheader(); w.writerows(rows)

def trend(points):
    """One trend value per calendar day from the first reading to the last; missing days carry the trend forward."""
    if not points:
        return []
    by_day = dict(points)
    day, t, out = points[0][0], points[0][1], []
    while day <= points[-1][0]:
        if day in by_day:
            t += ALPHA * (by_day[day] - t)
        out.append((day, t))
        day += dt.timedelta(days=1)
    return out

def weekly_rate(points, tr):
    last = tr[-1][0]
    recent = [p for p in points if (last - p[0]).days < WINDOW]
    if len(recent) < MIN_POINTS:
        return None
    xs = [(d - last).days for d, _ in tr if (last - d).days < WINDOW]
    ys = [v for d, v in tr if (last - d).days < WINDOW]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return slope * 7

def summary():
    pts = read()
    if not pts:
        return "No weigh-ins yet."
    tr = trend(pts)
    rate = weekly_rate(pts, tr)
    n = len([p for p in pts if (tr[-1][0] - p[0]).days < WINDOW])
    s = f"Trend {tr[-1][1]:.1f} lb ({len(pts)} weigh-ins, latest {pts[-1][1]:.1f} on {pts[-1][0]})."
    s += f" Rate {rate:+.1f} lb/week over the last {WINDOW} days." if rate is not None else f" Rate: needs {MIN_POINTS} weigh-ins in {WINDOW} days ({n} so far)."
    return s

if __name__ == "__main__":
    if len(sys.argv) > 1:
        log(float(sys.argv[1]), " ".join(sys.argv[2:]))
    print(summary())
