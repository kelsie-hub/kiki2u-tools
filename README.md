# Kiki2U 淘宝店小程序 · Kiki2U Taobao shop tools

这里存放 Kiki2U家｜澳洲直邮 淘宝店日常用的小程序，免得它们留在临时空间里丢掉。
This repository keeps the small programs used for the Kiki2U Taobao shop, so they are not lost when temporary workspaces are cleared.

## 放什么，不放什么 · What goes in, what never goes in

**放 · In:** 只放程序本身（.py 等），和说明它怎么用的文字。
Only the programs themselves and short notes on how to use them.

**绝不放 · Never:** 密码、API 密钥（OpenAI 等）、登录信息、价格表和成本表、客人资料、订单、图片和视频。
Passwords, API keys (OpenAI etc.), logins, price or cost sheets, customer data, orders, images or videos.

程序需要密钥时，从电脑的环境变量读取（例如 `OPENAI_API_KEY`），不写进文件。
When a program needs a key, it reads it from the computer's environment (for example `OPENAI_API_KEY`), never from a file in here.

每次提交前都会运行 `tools/check_secrets.py` 检查。
Every commit is checked first with `tools/check_secrets.py`.

## 每个文件夹是什么 · What each folder holds

| 文件夹 Folder | 做什么 What it does |
|---|---|
| `images-layout/` | 排版出图：把文案排成详情页的专业资料屏（1080×1440）等。Lays out the professional information screens for detail pages. |
| `banned-words/` | 违禁词扫描：交付前扫标题、文案、图上的字。Scans titles, copy and image text for Taobao banned words before delivery. |
| `pricing/` | 定价计算：按店里的定价规则算售价、利润。Works out selling prices and margins by the shop's pricing rules. |
| `chatgpt-briefs/` | 生成给 ChatGPT 出图用的说明稿（brief）。Generates the content brief that ChatGPT uses to make images. |
| `qc-ocr/` | 上传前检查：识别图上的字（OCR），查错字、违禁词、产品对不对。Checks images before upload: reads the text on them (OCR), looks for typos, banned words and the right product. |
| `tools/` | 仓库自己的检查工具。Checks for this repository itself. |

每个程序的具体用法写在它所在文件夹的 `README.md` 里。
How to run each program is written in the `README.md` inside its folder.

## 程序清单 · Program list

（程序到了以后在这里补上一行一个。One line per program is added here as programs arrive.）

| 程序 Program | 文件夹 Folder | 一句话 In one line |
|---|---|---|
| `check_secrets.py` | `tools/` | 提交前查有没有密钥、密码、私人资料。Looks for keys, passwords and private data before a commit. |
