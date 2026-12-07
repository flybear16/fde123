#!/usr/bin/env python3
"""根据 prompts.jsonl 和目检结果生成 manifest.jsonl。

- prompts.jsonl        每张图的"预期"标签（写提示词时想要的画面）
- visual_checks.jsonl  逐张目检结果（可选）：图里是否真的画出了预期内容

manifest 里有两套标签，别混用：
- intended_label / expected_codes  写提示词时想要的画面
- codes_definite / codes_possible  目检后画面里实际确定/可能存在的违规项

一张图常常同时命中多个违规项，负例也可能带着别的违规线索。
按违规项算精确率、召回率时用 codes_definite 作真值，
codes_possible 非空的（图, 违规项）组合单独统计，不计入对错。

用法: python3 -I scripts/build_manifest.py
"""
import json
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
OUT = ROOT / "images"


def read_jsonl(path):
    rows = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                obj = json.loads(line)
                if "_style" not in obj:
                    rows.append(obj)
    return rows


def main():
    entries = read_jsonl(SCRIPTS / "prompts.jsonl")
    checks = {c["id"]: c for c in read_jsonl(SCRIPTS / "visual_checks.jsonl")}
    manifest, missing = [], []
    for entry in entries:
        files = sorted(OUT.glob(f"{entry['id']}_*.jpg"))
        if not files:
            missing.append(entry["id"])
        check = checks.get(entry["id"], {})
        for file in files:
            manifest.append({
                "file": str(file.relative_to(ROOT)),
                "id": entry["id"],
                "code": entry["code"],
                "item": entry["item"],
                "intended_label": entry["intended_label"],
                "expected_codes": entry["expected_codes"],
                "zone": entry["zone"],
                "service_in_progress": entry["service_in_progress"],
                "hard_negative": entry["hard_negative"],
                "note": entry["note"],
                "visual_check": check.get("visual_check", "unchecked"),
                "visual_check_note": check.get("remark", ""),
                "codes_definite": check.get("codes_definite", []),
                "codes_possible": check.get("codes_possible", []),
                "synthetic": True,
                "source": "MiniMax-H3-Image via mmx",
            })
    (ROOT / "manifest.jsonl").write_text(
        "".join(json.dumps(m, ensure_ascii=False) + "\n" for m in manifest), encoding="utf-8"
    )

    by_label, by_check = {}, {}
    for m in manifest:
        by_label[m["intended_label"]] = by_label.get(m["intended_label"], 0) + 1
        by_check[m["visual_check"]] = by_check.get(m["visual_check"], 0) + 1
    print(f"images in manifest: {len(manifest)}")
    print(f"by intended_label:  {by_label}")
    print(f"by visual_check:    {by_check}")
    print(f"missing files:      {missing or 'none'}")


if __name__ == "__main__":
    main()
