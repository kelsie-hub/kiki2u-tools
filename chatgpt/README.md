# ChatGPT image scripts (Kiki2U Taobao sets, 12 Dec 2026)

Code only. No images, briefs, prices or keys. The OpenAI key is read from the environment variable OPENAI_API_KEY (falls back to the macOS Keychain item `openai-api-key`); it is never written to a file.
Paths were made generic: replace `USERNAME` and `GoogleDrive-ACCOUNT` with the real Mac user and Drive account folder before running.

| File | What it does |
|---|---|
| gpt_image_make.py | Image runner. `call({model,quality,size,refs},prompt,key)` sends a prompt plus reference images to the OpenAI image API and returns the result. `key()` reads the key. |
| finish_lib.py | Program typesetting with PIL: corner mark `mark()`, brief ingredient parser `parse_ing()`, English/Chinese split, full-ingredient pages `ing_pages()`, pack-photo tiles `tile()`, contact sheets `sheet()`. |
| cs08_full.py | Prompts for the Clear Skincare 08 full set (main images in 3:4 and 1:1, detail screens, blank-panel backgrounds, SKU). Run with screen names as arguments to redo only those. |
| cs08_finish.py | Typesets the Clear Skincare range and comparison screens on the blank-panel backgrounds, adds the corner mark, writes final JPGs and overviews. |
| medi01_full.py / medi01_finish.py | Same pair for Medicube 01 (2 products). |
| lrp01_full.py / lrp01_finish.py | Same pair for La Roche-Posay 01 Cicaplast (5 products, sizes to scale, comparison screen). |
| ingbg.py | Makes full-ingredient page backgrounds that show the real product and ingredient still-life at the top with a blank panel below. |

Method: each call gets the layout template image, 1-2 approved images of the same set as style anchors, and the real pack photos. Text comes only from the brief. Text-heavy screens (ingredients, comparison, range) are typeset by program so no character can be wrong. Each generated image is logged to ledger.txt (about US$0.06 each).

**Note:** the `USERNAME` / `GoogleDrive-ACCOUNT` path edit is untested; check paths on the first run.
