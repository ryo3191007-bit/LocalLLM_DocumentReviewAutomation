import requests

OLLAMA_URL = "http://host.docker.internal:11434/api/generate"

MODEL = "llama3.1:8b"


def improve_document(content):

    prompt = f"""
あなたは文書整形ツールです。

入力された文書だけを整形してください。

禁止事項:
- ルールを書き直す
- ルールを要約する
- 解説を書く
- コメントを書く
- 情報を追加する
- 推測する

入力文書:

<<<START>>>
{content}
<<<END>>>

整形後の文書だけを返してください。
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