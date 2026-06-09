import re


def _find_position(text: str, keyword: str):
    """
    keywordの位置（line, column）を返す
    """
    lines = text.splitlines()

    for i, line in enumerate(lines):
        col = line.find(keyword)
        if col != -1:
            return {
                "line": i + 1,
                "column": col + 1
            }

    return None


def _detect_section(text: str, keyword: str):
    """
    超簡易セクション検出
    # / ## / ### 見出し単位で探索
    """
    lines = text.splitlines()

    current_section = None

    for line in lines:
        stripped = line.strip()

        # 見出し判定
        if stripped.startswith("#"):
            current_section = stripped.replace("#", "").strip()

        if keyword in stripped:
            return current_section

    return None


def review_document(document: str, rules: list):

    results = []

    doc_lower = document.lower()

    for rule in rules:

        rule_lower = rule.lower()

        if rule_lower in doc_lower:

            results.append({
                "rule": rule,
                "status": "PASS",
                "reason": f"'{rule}' が存在",
                "location": None,
                "section": None
            })

        else:

            results.append({
                "rule": rule,
                "status": "NG",
                "reason": f"'{rule}' が存在しない",
                "location": None,
                "section": None
            })

    overall = "PASS" if all(r["status"] == "PASS" for r in results) else "NG"

    score = sum(1 for r in results if r["status"] == "PASS") / len(results)

    return {
        "overall": overall,
        "score": score,
        "rules": results
    }