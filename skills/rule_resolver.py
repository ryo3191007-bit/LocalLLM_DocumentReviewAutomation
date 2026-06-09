from config.settings import RULE_DIR


def resolve_rule_file(target_file):

    rule_file = (
        RULE_DIR
        / f"{target_file.stem}_RULE.md"
    )

    if not rule_file.exists():
        return None

    return rule_file