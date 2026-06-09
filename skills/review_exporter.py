from datetime import datetime
from config.settings import OUTPUT_DIR
import json


def export_review(file_path, result):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    base = file_path.stem

    date = datetime.now().strftime(
        "%Y%m%d"
    )

    output_file = (
        f"{base}_レビュー結果_{date}.json"
    )

    output_path = (
        OUTPUT_DIR / output_file
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            result,
            f,
            ensure_ascii=False,
            indent=2
        )

    return output_path