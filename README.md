# Mirai-Alpha Performance Replica

Synthetic performance replica demonstrating web performance bottlenecks ([`docs/before/`](docs/before/index.html)) and incremental optimization fixes ([`docs/after/`](docs/after/index.html)) measured locally with Lighthouse `13.8.0`. All copy and media assets (`ffmpeg` 720p video and Pillow-generated images) are synthetic placeholders with no analytics or external tracking scripts.

![Replica Mobile LCP Progression](docs/screenshots/replica-lcp-progression.png)

## Repository Structure

```text
Mirai-Alpha-performance-replica/
├── docs/
│   ├── index.html                  # Landing hub comparing /before/ and /after/ (GitHub Pages root)
│   ├── before/                     # Unoptimized baseline variant (JPGs, eager MP4, unused CDN script)
│   ├── after/                      # Optimized variant after Fixes 1-7 (WebP, preload, post-load video, defer, lazy)
│   └── screenshots/                # Viewport, Lighthouse report, and progression chart PNGs
├── runs/                           # 55 unedited .report.json + .report.html files & 9 summary-*.csv tables
├── summarize.py                    # Extracts Lighthouse JSON metrics to CSV
└── README.md                       # Commands, median tables, screenshots, and change log
```

## Visual Comparison (Before vs. Final After)

| Baseline (`/before/`) | Optimized (`/after/`) |
| :---: | :---: |
| ![Before Lighthouse Mobile](docs/screenshots/lighthouse-before-mobile-4.png)<br><sub>`replica-before-local-mobile-4` (LCP `5.7 s`, TBT `520 ms`, CLS `0.01`)</sub> | ![After Final Lighthouse Mobile](docs/screenshots/lighthouse-after-final-mobile-2.png)<br><sub>`replica-after-final-local-mobile-2` (LCP `1.1 s`, SI `1.2 s`, CLS `0`)</sub> |
| ![Before Desktop Render](docs/screenshots/replica-before-desktop.png)<br><sub>Desktop viewport render (`/before/`)</sub> | ![After Desktop Render](docs/screenshots/replica-after-desktop.png)<br><sub>Desktop viewport render (`/after/`)</sub> |
| ![Before Mobile Render](docs/screenshots/replica-before-mobile.png)<br><sub>Mobile viewport render (`/before/`)</sub> | ![After Mobile Render](docs/screenshots/replica-after-mobile.png)<br><sub>Mobile viewport render (`/after/`)</sub> |

## Before vs. After Medians (`statistics.median`, `n = 5` runs each)

| Variant / Mode | Score | LCP | TBT | CLS | FCP | Speed Index | Source |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Before — Mobile | 0.55 | 5.16 s (`5157.562 ms`) | 420.5 ms | 0 | 4207.962 ms | 4207.962 ms | [summary-before.csv](runs/summary-before.csv) |
| **Final After — Mobile** | **0.88** | **1.07 s (`1065.957 ms`)** | **465.0 ms** | **0** | **908.971 ms** | **1460.329 ms** | [summary-final.csv](runs/summary-final.csv) |
| Before — Desktop | 0.98 | 0.87 s (`874.628 ms`) | 25.5 ms | 0.0547 | 873.311 ms | 966.617 ms | [summary-before.csv](runs/summary-before.csv) |
| **Final After — Desktop** | **1.00** | **0.29 s (`286.536 ms`)** | **35.0 ms** | **0** | **240.690 ms** | **567.298 ms** | [summary-final.csv](runs/summary-final.csv) |

## Change Log (Mobile Medians, Lighthouse `13.8.0`)

| Step | Change | Summary File | Valid Runs | LCP Median | TBT Median | CLS Median |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Baseline (`/before/`) | Unoptimized replica baseline | [summary-before.csv](runs/summary-before.csv) | 5 | 5.16 s | 420.5 ms | 0 |
| Fix 1 | Resize and compress images (WebP, `srcset`, `sizes`) | [summary-fix1.csv](runs/summary-fix1.csv) | 4 (1 failed) | 4.59 s | 316.8 ms | 0.0101 |
| Fix 2 | Preload LCP image (`photo-1`) with `fetchpriority="high"` | [summary-fix2.csv](runs/summary-fix2.csv) | 5 | 4.63 s | 91.7 ms | 0 |
| Fix 3 | Show `webp` poster first; load and play MP4 video after `window.load` | [summary-fix3.csv](runs/summary-fix3.csv) | 5 | 3.36 s | 141.9 ms | 0 |
| Fix 4 | Remove unused ECharts library from `<head>` | [summary-fix4.csv](runs/summary-fix4.csv) | 5 | 1.12 s | 192.6 ms | 0 |
| Fix 5 | Defer `js/app.js`; load `js/widget.js` 2000 ms after `window.load` | [summary-fix5.csv](runs/summary-fix5.csv) | 5 | 0.95 s | 547.5 ms | 0.191 |
| Fix 6 | Lazy-load below-the-fold images (`photo-2` to `photo-4`), never the LCP image | [summary-fix6.csv](runs/summary-fix6.csv) | 5 | 1.04 s | 727.5 ms | 0.191 |
| Fix 7 | Reserve media space with HTML `width`/`height` and CSS `aspect-ratio: 16 / 9` | [summary-fix7.csv](runs/summary-fix7.csv) | 5 | 1.21 s | 579.0 ms | 0 |
| Fix 8 | `font-display: swap` | — | skipped | — | — | — |
| Final (`/after/`) | Final verified state | [summary-final.csv](runs/summary-final.csv) | 5 mobile + 5 desktop | 1.07 s (mob) / 0.29 s (desk) | 465.0 ms (mob) / 35.0 ms (desk) | 0 / 0 |

## Reproduction Commands

Start the local static server from `docs/`:

```powershell
cd docs
python -m http.server 8000
```

Run Lighthouse (`13.8.0`) from the repository root:

```powershell
# Mobile (5 runs, n = 1..5)
npx lighthouse http://localhost:8000/before/ --only-categories=performance --chrome-flags="--headless" --output=json --output=html --output-path=./runs/replica-before-local-mobile-1

# Desktop (5 runs, n = 1..5)
npx lighthouse http://localhost:8000/before/ --preset=desktop --only-categories=performance --chrome-flags="--headless" --output=json --output=html --output-path=./runs/replica-before-local-desktop-1
```

Replace `/before/` with `/after/` and adjust `--output-path` for fix and final runs. Summarize raw runs into CSV with:

```powershell
python summarize.py
```

### Skipped Fixes & Failed Runs

- **Skipped fix:** Fix 8 (`font-display: swap`) was skipped because the replica uses system fonts (`system-ui`) and loads no web fonts (`Fix 8: skipped, no web fonts`).
- **Failed run:** [runs/replica-after-fix1-local-mobile-2.report.json](runs/replica-after-fix1-local-mobile-2.report.json) exited `1` with Lighthouse `PROTOCOL_TIMEOUT` (`Waiting for DevTools protocol response has exceeded the allotted time. (Method: Tracing.start)`). Unedited output files are preserved in `runs/` and excluded from Fix 1's valid `n = 4` median.
