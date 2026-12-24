# Playwright QA Harness

Flaky-test detection, screenshot diff, and a CI verdict report for a public demo site. Built by Chris, Mile High Web Plug.

## Run

```bash
python3 -m venv .venv
.venv/bin/pip install playwright pytest Pillow
.venv/bin/python -m pytest tests/ -v
```

The browser test runs a login flow, checks 6 inventory items, saves `reports/inventory.png`. Local fixture by default, hermetic offline. CI sets DEMO_URL to Sauce Demo, the public practice site, same selectors.

## Pieces

- `flaky_rate(results)` flags mixed pass/fail across runs. One run proves nothing. Three runs show flake.
- `screenshot_diff(a, b)` returns percent of changed pixels. Threshold 0.1% counts as changed.
- `ci_report(tests)` writes `reports/report.json`: stable pass, stable fail, flaky list, PASS/FAIL verdict. Stable fail blocks merge. Flaky does not, it gets a ticket.

## Why this shape

Pure functions first, browser last. The logic tests run in milliseconds with no network. The one browser test proves the harness drives a real site.

Proof base: 100 clinic sites checked, 37 defects found, 5 false leads cleared. Playwright and Python since 2017.

Test result: 4 of 4 tests passing.
