# tools

`check_secrets.py`: 提交前查密钥、密码、邮箱、电话和不该放的文件类型（表格、图片等）。
Checks for keys, passwords, emails, phone numbers and forbidden file types (sheets, images) before a commit.

    python3 tools/check_secrets.py          # staged files
    python3 tools/check_secrets.py some/dir # a folder
