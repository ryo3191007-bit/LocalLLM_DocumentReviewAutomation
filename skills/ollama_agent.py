import requests

OLLAMA_URL = "http://host.docker.internal:11434/api/generate"

MODEL = "llama3.1:8b"


def ask_llm(user_input):

    prompt = f"""
あなたはファイル操作エージェントです。

利用可能なコマンドは以下のみです。

【create_file】
ファイルを新規作成

例:
{{
    "action": "create_file",
    "path": "README.md",
    "content": "# README"
}}

【read_file】
ファイルを読む

例:
{{
    "action": "read_file",
    "path": "README.md"
}}

【update_file】
ファイル内容を更新

例:
{{
    "action": "update_file",
    "path": "README.md",
    "content": "# Updated README"
}}

【delete_file】
ファイル削除

例:
{{
    "action": "delete_file",
    "path": "README.md"
}}

【list_files】
ファイル一覧取得

例:
{{
    "action": "list_files"
}}

ルール:

- JSONのみ返す
- 説明文は禁止
- markdown禁止
- ```禁止
- JSON以外は禁止

ユーザー要求:
{user_input}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]