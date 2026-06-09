def parse_rules(rule_text):

    rules = []

    for line in rule_text.splitlines():

        line = line.strip()

        if not line:
            continue

        if "が記載されていること" in line:

            rules.append(
                line.replace(
                    "が記載されていること",
                    ""
                ).strip()
            )

    return rules