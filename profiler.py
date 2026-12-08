"""Lightweight CSV column profiler using Python standard library only."""

from __future__ import annotations
import csv
import io
import statistics
from typing import Dict, List, Any


def profile_csv_text(text: str) -> Dict[str, Dict[str, Any]]:
    reader = csv.DictReader(io.StringIO(text.strip()))
    columns: Dict[str, List[str]] = {field: [] for field in (reader.fieldnames or [])}
    for row in reader:
        for field in columns:
            columns[field].append((row.get(field) or "").strip())

    report: Dict[str, Dict[str, Any]] = {}
    for field, values in columns.items():
        non_empty = [v for v in values if v != ""]
        nums: List[float] = []
        for v in non_empty:
            try:
                nums.append(float(v))
            except ValueError:
                pass
        info: Dict[str, Any] = {
            "count": len(values),
            "missing": len(values) - len(non_empty),
            "unique": len(set(non_empty)),
        }
        if nums and len(nums) == len(non_empty):
            info["min"] = min(nums)
            info["max"] = max(nums)
            info["mean"] = round(statistics.mean(nums), 4)
        report[field] = info
    return report
