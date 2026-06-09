import re


def extract_review_files(text):

    files = re.findall(
        r'([A-Za-z0-9_\-]+\.(?:md|txt))',
        text,
        re.IGNORECASE
    )

    if len(files) < 2:
        return None

    return {
        "target_file": files[0],
        "rule_file": files[1]
    }