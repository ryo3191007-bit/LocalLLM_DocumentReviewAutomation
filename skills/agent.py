import sys

from skills.bulk_reviewer import review_folder
from skills.file_selector import extract_review_files
from skills.ollama_agent import ask_llm

from config.settings import CI_THRESHOLD


if len(sys.argv) > 1:
    user_input = sys.argv[1]
else:
    user_input = "このフォルダのmd全部レビューして"
    
# =========================
# ① フォルダ横断レビュー
# =========================
if (
    "全部" in user_input
    or "フォルダ" in user_input
    or "md全部" in user_input
):

    print("\nフォルダレビュー開始")

    results = review_folder()

    total = len(results)

    ng_count = sum(
        1
        for r in results
        if r["overall"] == "NG"
    )

    pass_count = sum(
        1
        for r in results
        if r["overall"] == "PASS"
    )

    skip_count = sum(
        1
        for r in results
        if r["overall"] == "SKIP"
    )

    # =========================
    # スコア集計
    # =========================

    scores = [
        r["score"]
        for r in results
        if "score" in r
    ]

    average_score = (
        sum(scores) / len(scores)
        if scores
        else 0
    )

    print("\n=== CI RESULT ===")
    print(f"TOTAL: {total}")
    print(f"PASS: {pass_count}")
    print(f"NG: {ng_count}")
    print(f"SKIP: {skip_count}")
    print(
        f"AVERAGE SCORE: "
        f"{average_score:.2f}"
    )

    print("\n=== SUMMARY ===")
    print(results)

# =========================
# CI判定
# =========================

fail_reasons = []

if ng_count > 0:

    fail_reasons.append(
        f"NGあり ({ng_count}件)"
    )

if average_score < CI_THRESHOLD:

    fail_reasons.append(
        f"平均スコア不足 "
        f"({average_score:.2f} < {CI_THRESHOLD})"
    )

if fail_reasons:

    print("\n❌ CI FAILED")

    for reason in fail_reasons:

        print(f"理由: {reason}")

    sys.exit(1)

print("\n✅ CI PASSED")
sys.exit(0)

# =========================
# ② 単体レビュー
# =========================

review_files = extract_review_files(
    user_input
)

if review_files:

    print("\nレビュー対象")
    print(review_files["target_file"])

    print("\nレビュー基準")
    print(review_files["rule_file"])

    sys.exit(0)

# =========================
# ③ フォールバック（LLM）
# =========================

print("\nLLMルートへ")

response = ask_llm(
    user_input
)

print("\n=== LLM RESPONSE ===")
print(response)