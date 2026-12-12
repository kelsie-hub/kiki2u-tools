# Kiki2U 淘宝店小程序 · Kiki2U Taobao shop tools

这里存放 Kiki2U家｜澳洲直邮 淘宝店日常用的小程序，免得它们留在临时空间里丢掉。
This repository keeps the small programs used for the Kiki2U Taobao shop, so they are not lost when temporary workspaces are cleared.

## 放什么，不放什么 · What goes in, what never goes in

**放 · In:** 只放程序本身，和说明怎么用的文字。
Only the programs themselves and short notes on how to use them.

**绝不放 · Never:** 密码、API 密钥（OpenAI 等）、登录信息、价格表和成本表、客人资料、订单、图片和视频、整份上架文案。
Passwords, API keys (OpenAI etc.), logins, price or cost sheets, customer data, orders, images or videos, full listing copy.

程序需要密钥时，从电脑的环境变量读取（例如 `OPENAI_API_KEY`），不写进文件。每次提交前都用 `tools/check_secrets.py` 检查一遍。
A program that needs a key reads it from the computer's environment (for example `OPENAI_API_KEY`), never from a file here. Every commit is checked first with `tools/check_secrets.py`.

## 每个文件夹是什么 · What each folder holds

| 文件夹 Folder | 做什么 What it does |
|---|---|
| `pro/` | Claude 的专业资料屏：把一个链接的资料（.json）排成详情页长图，按品牌配色。附 4 个做好的样例（理肤泉01、Medicube01、DermaVeen01、Clear Skincare08）。Lays out Claude's professional information screens for a detail page in the brand's colours, from one .json per listing; 4 finished examples included. |
| `tanv4/` | 中文字体小帮手，`pro/` 要用它。Chinese font helper that `pro/` needs. |
| `briefs/` | 给 ChatGPT 出图的说明稿：生成 brief、清掉内部用词（库存、myAPI、RRP）、和官网逐条对照、标记核对状态、整批跑。Builds the content brief for ChatGPT images, strips internal wording, checks it against the official site point by point, marks it checked, and runs a batch. |
| `qc/` | 上传前检查 ChatGPT 的图：识别图上的字（OCR）再扫违禁词；检查全成分有没有连在一起或拼错。Checks ChatGPT images before upload: reads the text on them, scans for banned words, and audits ingredient lists for joined or misspelt names. |
| `oral7/` | 违禁词扫描 `scan.sh`。Banned-word scan. |
| `lrp/` | 成分和研究小帮手：英文成分转国家标准中文名、成分名修正、重点成分的研究说明和来源、旧版吸引版屏。Ingredient and research helpers: English INCI to standard Chinese names, name fixes, research lines with sources, older attractive-style screens. |
| `bv5/` | 10–11 日的单品套图程序（旧样式，留作参考）。The 10–11 Dec per-product set builders (older look, kept for reference). |
| `chatgpt/` | ChatGPT 出图：把说明稿和参考图发给 OpenAI 出图（密钥从电脑环境变量或钥匙串读取，不在文件里），再用程序排上成分、对比等文字屏，加角标。附 Clear Skincare08、Medicube01、理肤泉01 三套的例子。Makes ChatGPT images through the OpenAI API (key read from the computer, never stored here), then typesets text-heavy screens and the corner mark by program; 3 example sets included. |
| `pricing/` | 定价计算：按店里的规则（汇率、运费、平台立减、35% 利润、两件装）算售价，并自查利润太低或大小规格价格倒挂。不含任何价格表或同行价。Works out selling prices by the shop rules and self-checks thin margins and size inversions. No price sheets or competitor prices. |
| `tools/` | 仓库自己的检查工具。Checks for this repository itself. |

每个程序的详细用法见 [SOURCE-NOTES.md](SOURCE-NOTES.md)（做这些程序的 Claude 写的说明）。
How to run each program is in [SOURCE-NOTES.md](SOURCE-NOTES.md), written by the Claude that made them.

## 用之前要知道 · Before running anything

- 程序里的路径还指向原来的临时文件夹（`/tmp/...`），换电脑用之前要改路径。
  Paths inside the programs still point at the old temporary folders (`/tmp/...`); change them before running elsewhere.
- 要装 Python、Pillow、numpy，`qc/` 还要 rapidocr-onnxruntime；字体用 Noto Sans CJK 和 Inter。
  Needs Python, Pillow and numpy; `qc/` also needs rapidocr-onnxruntime; fonts are Noto Sans CJK and Inter.
- 没放进来的（是资料不是程序）：各链接的文案模块 `lrp/*_listings.py`、官网图片、IECIC 成分表 csv、价格表。
  Left out as data, not code: the listing copy modules `lrp/*_listings.py`, official photos, the IECIC ingredient csv, price sheets.

## 已知待改 · Known to-do

- `chatgpt/`：路径里的 Mac 用户名和 Drive 账户已换成 `USERNAME`、`GoogleDrive-ACCOUNT`，第一次用时要换回真实路径（这一改动还没试跑过）。
  `chatgpt/`: the Mac user and Drive account in paths were replaced with `USERNAME` and `GoogleDrive-ACCOUNT`; put the real ones back before running (this edit is untested).

- `lrp/mk_inci.py`：12 日 Kelsie 定的规矩（含「硬」字的标准中文成分名照写，例如 硬脂酸）还没写进程序的禁用词逻辑。
  `lrp/mk_inci.py`: Kelsie's 12 Dec ruling (write standard Chinese ingredient names that contain 硬, such as 硬脂酸) is not yet in its ban logic.
