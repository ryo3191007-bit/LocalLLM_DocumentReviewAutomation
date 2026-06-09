import re

def extract_review_files(text):

    # target
    target_match = re.search(r"([A-Za-z0-9_\-]+\.md)", text)

    # rule
    rule_match = re.search(r"([A-Za-z0-9_\-]+_RULE\.md)", text)

    if not target_match or not rule_match:
        return None

    return {
        "target_file": target_match.group(1),
        "rule_file": rule_match.group(1)
    }