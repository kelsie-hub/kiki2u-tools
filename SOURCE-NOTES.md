# Kiki2U tools (copied 12 Dec 2026 from the listing thread's scratch folders)

Code only. No keys, passwords, price sheets or images. Paths inside the scripts still point at the old scratch folders (`/tmp/...scratchpad`, `/tmp/pro`, `/tmp/briefs`, `/tmp/qc`): change `SP`/paths before running.

## pro/ : Claude's professional info screens (1080 px wide, continuous detail page)
- `pro.py <spec.json> <outdir>`: renders 资料01… screens in the brand's colours. Style `clean` = glass cards, title band on screen 01 only, shop bar on the last screen only, variable heights. Supports official photos (`img` {img, crop, w, cap}) on ingredient and rows screens, per-ingredient `photo`, RGBA cutout podium (`cut`), multi-SKU bilingual INCI pages (`inci_list`, 17 rows per page, names never cut). Needs `tanv4/cjk.py` (font helper), Pillow, numpy, Noto Sans CJK + Inter fonts.
- `*.json`: finished specs (La Roche-Posay 01 v8, Medicube 01 v4, DermaVeen 01 v2, Clear Skincare 08 v2). Photo paths point at the scratchpad `brand_off/` and `lrp/src/` folders.

## briefs/ : content briefs for the ChatGPT image thread
- `gen_brief.py <id> <module> "<brand look>"`: builds a brief from a listing module. `clean2.py` strips internal wording (stock, myAPI, RRP) and applies the wording map. `post.py` adds the data and INCI-note sections. `runq.py` + `queue.tsv` run a batch.
- `cmp.py` / `cmp2.py <id> <module> <official.json>`: print official facts beside the brief's SKU lines for the point-by-point check. `mark.py <id> "<note>"` sets the 核对状态 line.

## qc/ : checking ChatGPT images before upload
- `ocr.py`: per-image OCR (rapidocr-onnxruntime), then the banned-word scan. `inci_audit.py`: audits INCI lists for joined or misspelt names.

## oral7/scan.sh : banned-word scan
- `bash oral7/scan.sh <file> | grep -v "^==" | grep -v "^1:PAT"` must print nothing.

## lrp/ : shared helpers
- `mk_inci.py` (English INCI → NMPA Chinese names; needs the IECIC csv), `inci_tokfix.py` (token fixes and AU aliases), `research.py` (key-ingredient research lines with sources), `v3gen.py` (older 吸引版 screens), `en_clean.py`, `inci_fill.py`.

## bv5/ : the 10–11 Dec per-product set builders and review renderers (older look, kept for reference)

Not copied (data, not code): the listing modules `lrp/*_listings.py` (all listing copy), official photo folders, the IECIC csv, price sheets.
