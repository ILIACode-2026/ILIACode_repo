"""Génère un CSV + rapport HTML autonome à partir des résumés JSON k6 réels."""
from __future__ import annotations

import csv
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT_CSV = ROOT / "perf" / "k6" / "report.csv"
OUT_HTML = ROOT / "perf" / "k6" / "report.html"


def _extract(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    metrics = data.get("metrics", {})
    reqs = metrics.get("http_reqs", {}).get("values", {})
    dur = metrics.get("http_req_duration", {}).get("values", {})
    failed = metrics.get("http_req_failed", {}).get("values", {})
    return {
        "scenario": path.stem.replace("summary-", ""),
        "requests": int(reqs.get("count", 0)),
        "rps": round(float(reqs.get("rate", 0.0)), 2),
        "p50_ms": round(float(dur.get("med", 0.0)), 2),
        "p95_ms": round(float(dur.get("p(95)", 0.0)), 2),
        "p99_ms": round(float(dur.get("p(99)", 0.0)), 2),
        "http_error_pct": round(float(failed.get("rate", 0.0)) * 100, 2),
    }


def main() -> None:
    files = sorted(ROOT.glob("summary-*.json"))
    rows = [_extract(f) for f in files]
    if not rows:
        print("Aucun fichier summary-*.json trouvé.")
        return

    with OUT_CSV.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    max_p95 = max(r["p95_ms"] for r in rows) or 1.0
    table_rows = "\n".join(
        f"<tr><td>{html.escape(r['scenario'])}</td><td>{r['requests']}</td>"
        f"<td>{r['rps']}</td><td>{r['p50_ms']} ms</td><td>{r['p95_ms']} ms</td>"
        f"<td>{r['p99_ms']} ms</td><td>{r['http_error_pct']}%</td></tr>"
        for r in rows
    )
    bars = "\n".join(
        f"<div style='margin:8px 0'><strong>{html.escape(r['scenario'])}</strong> "
        f"({r['p95_ms']} ms)<div style='background:#e5e7eb;height:18px;border-radius:6px'>"
        f"<div style='background:#18181b;height:18px;border-radius:6px;width:{max(2, int(r['p95_ms']/max_p95*100))}%'></div></div></div>"
        for r in rows
    )
    doc = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<title>ILIACode B6 · Rapport k6</title>
<style>body{{font-family:Inter,system-ui,sans-serif;max-width:900px;margin:40px auto;padding:0 16px;color:#111}}
table{{width:100%;border-collapse:collapse;margin:20px 0}}th,td{{border:1px solid #e5e7eb;padding:8px 10px;text-align:left}}
th{{background:#f4f4f5}}.note{{background:#f8fafc;border-left:4px solid #18181b;padding:12px;margin:16px 0;font-size:14px}}</style></head>
<body><h1>ILIACode B6 · Rapport de performance k6</h1>
<div class="note">Mesures issues exclusivement des fichiers <code>summary-*.json</code> locaux. Un VU k6 ne correspond pas à un batch GPU vLLM.</div>
<table><thead><tr><th>Scénario</th><th>Requêtes</th><th>RPS</th><th>p50</th><th>p95</th><th>p99</th><th>Erreurs HTTP</th></tr></thead>
<tbody>{table_rows}</tbody></table>
<h2>Comparaison latence p95</h2>{bars}
</body></html>"""
    OUT_HTML.write_text(doc, encoding="utf-8")
    print(f"Exporté : {OUT_CSV} et {OUT_HTML} ({len(rows)} scénarios)")


if __name__ == "__main__":
    main()
