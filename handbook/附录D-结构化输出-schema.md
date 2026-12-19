# 附录 D　结构化输出 schema

> 版本 v0.1 ｜ 更新 2026-12-01 ｜ 所属：[FDE 实施手册](README.md)

```json
{
  "image_id": "string",
  "store_id": "string",
  "zone": "work_bay | passage | reception | waste_storage | facade | other",
  "context": {
    "service_in_progress": true,
    "capture_source": "staff_selfie | supervisor | fixed_camera",
    "captured_at": "ISO 8601"
  },
  "quality": {
    "usable": true,
    "issues": ["blur | too_dark | overexposed | wrong_angle | duplicate"]
  },
  "verdict": "pass | violation | uncertain | unjudgeable",
  "unjudgeable_reason": "string | null",
  "violations": [
    {
      "code": "EH-01",
      "name": "工位地面油污或积水",
      "severity": "minor | major | critical",
      "confidence": 0.0,
      "evidence": "看到了什么、在哪里、多大范围",
      "matched_rule": "命中的规则原文",
      "bbox": [0, 0, 0, 0]
    }
  ]
}
```

输出后校验：

- JSON 合法且符合 schema。
- code 在判罚标准表当前版本内。
- verdict 与 violations 一致：pass 时 violations 为空。
- verdict 为 violation 时，evidence 与 matched_rule 非空。
- severity 与判罚标准表登记的等级一致。
