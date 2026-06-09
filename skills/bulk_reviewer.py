from skills.rule_parser import parse_rules
from skills.rule_reviewer import review_document
from skills.review_exporter import export_review
from skills.file_finder import find_md_files
from skills.rule_resolver import resolve_rule_file


def review_folder():

    md_files = find_md_files()

    results_summary = []

    print(f"\n対象ファイル数: {len(md_files)}")

    for file_path in md_files:

        print(f"\nレビュー中: {file_path}")

        # 対応ルール取得
        rule_file = resolve_rule_file(file_path)

        if rule_file is None:

            print(
                f"⚠️ ルール未定義: {file_path.name}"
            )

            results_summary.append({
                "file": str(file_path),
                "overall": "SKIP",
                "output": None
            })

            continue

        # ルール読込
        rule_text = rule_file.read_text(
            encoding="utf-8"
        )

        rules = parse_rules(rule_text)

        # 対象ドキュメント読込
        doc = file_path.read_text(
            encoding="utf-8"
        )

        # レビュー実行
        result = review_document(
            doc,
            rules
        )

        # JSON出力
        output_path = export_review(
            file_path,
            result
        )

        results_summary.append({
           "file": str(file_path),
           "overall": result["overall"],
           "score": result["score"],
           "output": str(output_path)
        })

        print(f"ルール: {rule_file.name}")
        print(f"結果: {result['overall']}")
        print(f"出力: {output_path}")

    return results_summary