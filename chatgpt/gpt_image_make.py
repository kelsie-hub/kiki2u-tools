#!/usr/bin/env python3
"""Make Taobao images with the OpenAI image API (ChatGPT-style).
Usage: gpt_image_make.py prompts.json outdir
prompts.json = {"model":..., "quality":..., "size":..., "refs":[paths], "items":[{"name":"01-X","prompt":"..."}]}
Key comes from macOS Keychain service 'openai-api-key' and is never printed.
Writes usage.json with token counts per image for cost tracking."""
import base64, json, os, subprocess, sys, time, urllib.request, uuid

def key():
    import os
    k = os.environ.get("OPENAI_API_KEY")
    if k: return k.strip()
    return subprocess.check_output(["security", "find-generic-password", "-s", "openai-api-key", "-w"]).decode().strip()

def multipart(fields, files):
    b = uuid.uuid4().hex
    out = []
    for k, v in fields.items():
        out += [f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode()]
    for k, p in files:
        ct = "image/png" if p.lower().endswith(".png") else "image/jpeg"
        out += [f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"; filename=\"{os.path.basename(p)}\"\r\nContent-Type: {ct}\r\n\r\n".encode(), open(p, "rb").read(), b"\r\n"]
    out.append(f"--{b}--\r\n".encode())
    return b, b"".join(out)

def call(cfg, prompt, K):
    fields = {"model": cfg["model"], "prompt": prompt, "size": cfg.get("size", "1024x1536"), "quality": cfg.get("quality", "high"), "n": "1"}
    refs = cfg.get("refs", [])
    if refs:
        b, body = multipart(fields, [("image[]", p) for p in refs])
        req = urllib.request.Request("https://api.openai.com/v1/images/edits", data=body, headers={"Authorization": f"Bearer {K}", "Content-Type": f"multipart/form-data; boundary={b}"})
    else:
        req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=json.dumps(fields).encode(), headers={"Authorization": f"Bearer {K}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)

def main():
    cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    K = key(); usage = []
    only = set(sys.argv[3:])
    for it in cfg["items"]:
        if only and it["name"] not in only: continue
        dest = os.path.join(out, it["name"] + ".png")
        if os.path.exists(dest): continue
        for attempt in range(3):
            try:
                t = time.time(); d = call(cfg, it["prompt"], K)
                open(dest, "wb").write(base64.b64decode(d["data"][0]["b64_json"]))
                usage.append({"name": it["name"], "secs": round(time.time() - t), "usage": d.get("usage")})
                print(it["name"], "ok", usage[-1]["secs"], "s", d.get("usage"), flush=True)
                break
            except urllib.error.HTTPError as e:
                print(it["name"], "HTTP", e.code, e.read()[:400], flush=True); time.sleep(5 * (attempt + 1))
            except Exception as e:
                print(it["name"], "err", e, flush=True); time.sleep(5 * (attempt + 1))
    uf = os.path.join(out, "usage.json")
    old = json.load(open(uf)) if os.path.exists(uf) else []
    json.dump(old + usage, open(uf, "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
