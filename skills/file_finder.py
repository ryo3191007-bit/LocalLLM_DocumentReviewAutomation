from config.settings import INPUT_DIR


def find_md_files():

    md_files = []

    for file in INPUT_DIR.glob("*.md"):

        if file.name.endswith("_RULE.md"):
            continue

        if "_レビュー結果_" in file.name:
            continue

        md_files.append(file)

    return md_files