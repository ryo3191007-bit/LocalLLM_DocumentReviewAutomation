import re

def resolve_intent(text):

    # ① RULEファイル検出
    rule_match = re.search(r"([A-Za-z0-9_\-]+_RULE\.md)", text)

    # ② 明示MDファイル
    md_match = re.search(r"([A-Za-z0-9_\-]+\.md)", text)

    # ③ 「レビューして」系の前の単語を拾う
    review_match = re.search(r"([A-Za-z0-9_\-]+)\s*レビュー", text)

    target = None
    rule = None

    # RULE
    if rule_match:
        rule = rule_match.group(1)

    # target（優先順位：md → レビュー文脈）
    if md_match:
        target = md_match.group(1)
    elif review_match:
        target = review_match.group(1) + ".md"

    # 成功条件
    if target:
        return {
            "target": target,
            "rule": rule or target.replace(".md", "_RULE.md")
        }

    return None