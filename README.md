# Mirai-Alpha Performance Replica

Synthetic performance replica demonstrating web performance bottlenecks (`docs/before/`) and incremental fixes (`docs/after/`) measured locally with Lighthouse `13.8.0`. All copy and media assets (`ffmpeg` 720p video and Pillow-generated images) are synthetic placeholders with no analytics or external tracking scripts.

## Repository Structure

- `docs/before/` — Unoptimized baseline replica page (autoplay 720p MP4 hero video, 3000 px JPGs shown at 600 px with no dimensions, unused blocking ECharts script in `<head>`, render-blocking local scripts)
- `docs/after/` — Optimized replica page after Fixes 1–7 (Fix 8 skipped because only system fonts are used)
- `summarize.py` — Extracts Lighthouse metrics from `runs/*.report.json` to CSV
- `runs/` — Unedited `.report.json`, `.report.html`, and UTF-8 `summary-*.csv` files for all 55 runs

## Reproduction Commands

Start the local static server from `docs/`:

```powershell
cd docs
python -m http.server 8000
```

Run Lighthouse (`13.8.0`) from the repository root (single-line PowerShell form):

```powershell
# Mobile (5 runs, n = 1..5)
npx lighthouse http://localhost:8000/before/ --only-categories=performance --chrome-flags="--headless" --output=json --output=html --output-path=./runs/replica-before-local-mobile-1

# Desktop (5 runs, n = 1..5)
npx lighthouse http://localhost:8000/before/ --preset=desktop --only-categories=performance --chrome-flags="--headless" --output=json --output=html --output-path=./runs/replica-before-local-desktop-1
```

Replace `/before/` with `/after/` and the `--output-path` name for the fix and final runs (`replica-after-fix1-local-mobile-1` .. `5`, `replica-after-final-local-mobile-1` .. `5`, `replica-after-final-local-desktop-1` .. `5`).

Summarize runs to UTF-8 CSV:

```powershell
python summarize.py
```

Medians are calculated using Python `statistics.median` over all valid completed runs in each `runs/summary-<name>.csv` file.

## Before vs. After Medians (`statistics.median`, `n = 5` runs each)

| Variant / Mode | Score | LCP | TBT | CLS | FCP | Speed Index |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Before — Mobile (`runs/summary-before.csv`) | 0.55 | 5.16 s (5157.562 ms) | 420.5 ms | 0 | 4207.962 ms | 4207.962 ms |
| Final After — Mobile (`runs/summary-final.csv`) | 0.88 | 1.07 s (1065.957 ms) | 465.0 ms | 0 | 908.971 ms | 1460.329 ms |
| Before — Desktop (`runs/summary-before.csv`) | 0.98 | 0.87 s (874.628 ms) | 25.5 ms | 0.0547 | 873.311 ms | 966.617 ms |
| Final After — Desktop (`runs/summary-final.csv`) | 1.00 | 0.29 s (286.536 ms) | 35.0 ms | 0 | 240.690 ms | 567.298 ms |

## Change Log (Mobile Medians, Lighthouse `13.8.0`)

| Step | Change | Summary File | Valid Runs | LCP Median | TBT Median | CLS Median |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Baseline (`/before/`) | Unoptimized replica baseline | `runs/summary-before.csv` | 5 | 5.16 s | 420.5 ms | 0 |
| Fix 1 | Resize and compress images (WebP, `srcset`, `sizes`) | `runs/summary-fix1.csv` | 4 (1 failed) | 4.59 s | 316.8 ms | 0.0101 |
| Fix 2 | Preload LCP image (`photo-1`) with `fetchpriority="high"` | `runs/summary-fix2.csv` | 5 | 4.63 s | 91.7 ms | 0 |
| Fix 3 | Show `webp` poster first; load and play MP4 video after `window.load` | `runs/summary-fix3.csv` | 5 | 3.36 s | 141.9 ms | 0 |
| Fix 4 | Remove unused ECharts library from `<head>` | `runs/summary-fix4.csv` | 5 | 1.12 s | 192.6 ms | 0 |
| Fix 5 | Defer `js/app.js`; load `js/widget.js` 2000 ms after `window.load` | `runs/summary-fix5.csv` | 5 | 0.95 s | 547.5 ms | 0.191 |
| Fix 6 | Lazy-load below-the-fold images (`photo-2` to `photo-4`), never the LCP image | `runs/summary-fix6.csv` | 5 | 1.04 s | 727.5 ms | 0.191 |
| Fix 7 | Reserve media space with HTML `width`/`height` and CSS `aspect-ratio: 16 / 9` | `runs/summary-fix7.csv` | 5 | 1.21 s | 579.0 ms | 0 |
| Fix 8 | `font-display: swap` | — | skipped | — | — | — |
| Final (`/after/`) | Final verified state | `runs/summary-final.csv` | 5 mobile + 5 desktop | 1.07 s (mob) / 0.29 s (desk) | 465.0 ms (mob) / 35.0 ms (desk) | 0 / 0 |

### Notes on Skipped Fixes & Failed Runs

- **Skipped fix**: Fix 8 (`font-display: swap`) was skipped because the replica uses system fonts (`system-ui`) and loads no web fonts (`Fix 8: skipped, no web fonts`).
- **Failed run**: `runs/replica-after-fix1-local-mobile-2.report.json` exited `1` with Lighthouse `PROTOCOL_TIMEOUT` (`Waiting for DevTools protocol response has exceeded the allotted time. (Method: Tracing.start)`). Its unedited output files are preserved in `runs/` and excluded from the valid `n = 4` median calculation for Fix 1.
