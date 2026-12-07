#!/usr/bin/env python3
"""统计已整理且标识唯一的分析记录，不作身份或语义推断。"""
import argparse
import json
from pathlib import Path


def count_records(records, attribute):
    if not isinstance(records, list):
        raise ValueError("输入必须是数组")
    seen = set()
    groups = {}
    included = 0
    for row in records:
        if not isinstance(row, dict):
            raise ValueError("每条记录必须是对象")
        rid = row.get("record_id")
        if not isinstance(rid, str) or not rid.strip() or rid in seen:
            raise ValueError("record_id 必须非空且唯一")
        seen.add(rid)
        if type(row.get("include")) is not bool:
            raise ValueError("include 必须明确为 true 或 false")
        funcs = row.get("functions", [])
        if not isinstance(funcs, list) or any(not isinstance(f, str) or not f.strip() for f in funcs):
            raise ValueError("functions 必须为非空字符串组成的数组")
        attrs = row.get("attributes", {})
        if not isinstance(attrs, dict):
            raise ValueError("attributes 必须是对象")
        value = attrs.get(attribute)
        if value is not None and type(value) is not bool:
            raise ValueError("属性值必须为 true、false 或 null")
        if not row["include"]:
            continue
        included += 1
        for key in {("overall", "Overall")} | {("function", f) for f in set(funcs or ["Unknown"])}:
            g = groups.setdefault(key, {"N": 0, "n": 0, "k": 0})
            g["N"] += 1
            g["n"] += value is not None
            g["k"] += value is True
    output = []
    for (kind, name), g in sorted(groups.items()):
        output.append({"kind": kind, "group": name, **g, "unknown": g["N"] - g["n"],
                       "share_all": g["k"] / g["N"],
                       "share_known": g["k"] / g["n"] if g["n"] else None})
    return {"attribute": attribute, "raw_records": len(records), "included_records": included,
            "excluded_records": len(records) - included, "groups": output,
            "note": "职能组存在重叠；计数对象是已整理记录，不代表已核实的公司编制。"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--attribute", required=True)
    args = parser.parse_args()
    result = count_records(json.loads(args.input.read_text(encoding="utf-8")), args.attribute)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
