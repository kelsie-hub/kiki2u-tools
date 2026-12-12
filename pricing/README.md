# pricing/ : own-shop Taobao pricing (thread "Price products for Kelsie's Taobao shop")

Code only. No price sheets or cost exports. Method lives in the skill taobao-own-shop-pricing; these scripts apply it in bulk. Paths inside point at the old scratch folder (`sk/src`, `sk/v2`, `dl/api.csv`): change them before running.

Maths (all scripts): rate R = 4.39 CNY/AUD; received = price x 0.88 (12% 官方立减); billed weight = max(1, ceil((weight x qty + 0.25) x 10) / 10) kg; AU freight = (kg x 9.1 + 1) x R; buyer pays 24 + 20 per extra 0.5 kg; received >= 500 means we pay all freight; prices end in 8; two-pack = x1.8.

- `fn.py`: the shared functions only (R, nice, wt, ship, real, price_at, up). Import this, not allb.py.
- `base.py`: first, simpler version (flat 21 CNY shipping) used for RoC and the Korean brands. Kept for reference; prefer fn.py.
- `gen.py src.csv out.csv Brand CODE '<json [[regex,lo,hi,note],...]>' ['{"pde":weight}']`: generic pricer for one brand from a cost CSV (columns incl. pde, name, regcost, rrp, csp). The JSON is the Taobao competitor table; no match = about 40%. Env ST / NOTE / CONCL override the status, note and conclusion columns (used for drafts).
- `allb.py` (not committed): the 11 AU/NZ brands run. Runs on import and needs `dl/api.csv`. Holds the weight guesser, the cost-doubt test (cost >= 0.85 RRP), the tier logic (35% in reach, ~40% no competitor, 20% floor) and each brand's competitor regex table as of 7 Dec 2026 (market observations, will go stale).
- `lt.py src.csv out.csv`: Loving Tan run; example of a per-brand market table M on top of fn.py.
- `scan.py`: self-check over the output CSVs: items under 30% real margin and size inversions (small size priced >= large). Needs the 估重 column at index 18, so older RoC/Korean layouts are skipped.
- `ladder.py`: RRP ladder for multi-size families: price = max(35% price, nice(RRP x 6.2, +15 if under 100)). Writes ladder.json (not copied).

Rules added after these were written (apply by hand or add to the code): six-point self-check before a price is usable; items >= 500 mL/g at 35%, never the 20% floor; a small size that costs more than the large one is still listed at its own 35% price; single item under 20% gets +10 CNY; two-pack under 20% = no two-pack deal.

**Not in this repository:** `allb.py` and `lt.py`, because they hold competitor price observations inside the code. Their logic (weight guess, cost-doubt test, tier logic, per-brand market table) is described above.
