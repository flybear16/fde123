#!/usr/bin/env python3
"""用 MiniMax mmx 生成 mock 巡检照片。

mmx 的 HTTP 客户端只接受 http(s) 代理，遇到 socks 代理地址会直接报错，
所以这里只给 mmx 子进程去掉代理变量（MiniMax 域名本来就在 no_proxy 里，意为直连）。
已经生成过的 id 会跳过：H3 接口不幂等，重试会重复计费。

用法: python3 -I scripts/generate.py [并发数]
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
OUT = ROOT / "images"
LOGS = ROOT / "logs"
PROXIES = ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy")
DEFAULT_MODEL = "MiniMax-H3-Image"


def load(path):
    entries, style = [], ""
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        if "_style" in obj:
            style = obj["_style"]
        else:
            entries.append(obj)
    return entries, style


def generated(entry):
    return sorted(OUT.glob(f"{entry['id']}_*.jpg"))


def generate(args):
    entry, style = args
    if generated(entry):
        return entry["id"], "skip"
    env = {k: v for k, v in os.environ.items() if k not in PROXIES}
    cmd = [
        "mmx", "image", "generate",
        "--model", entry.get("model", DEFAULT_MODEL),
        "--aspect-ratio", entry.get("ratio", "3:4"),
        "--area", entry.get("area", "2K"),
        "--output-format", "jpg",
        "--prompt", f"{entry.get('style', style)} {entry['prompt']}",
        "--out-dir", str(OUT),
        "--out-prefix", entry["id"],
    ]
    try:
        proc = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=660)
        output = proc.stdout + proc.stderr
    except subprocess.TimeoutExpired as exc:
        output = f"TIMEOUT\n{exc.stdout or ''}\n{exc.stderr or ''}"
    (LOGS / f"{entry['id']}.log").write_text(output, encoding="utf-8")
    ok = "ok" if generated(entry) and "TIMEOUT" not in output[:7] else "FAIL"
    return entry["id"], ok


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    OUT.mkdir(exist_ok=True)
    LOGS.mkdir(exist_ok=True)
    entries, style = load(SCRIPTS / "prompts.jsonl")
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(generate, [(e, style) for e in entries]))
    for entry_id, status in results:
        print(f"{status:5} {entry_id}")
    failed = [i for i, s in results if s == "FAIL"]
    print(f"\ntotal={len(results)} failed={len(failed)}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
