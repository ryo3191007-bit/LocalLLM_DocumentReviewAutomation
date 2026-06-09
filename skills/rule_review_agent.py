import requests
import json

OLLAMA_URL = "http://host.docker.internal:11434/api/generate"

MODEL = "llama3.1:8b"

def review_document(document, rule):

```
prompt = f"""
```

あなたは厳格なレビューツールです。

レビュー対象:

{document}

レビュー基準:

{rule}

絶対ルール:

* 推測禁止
* 補完禁止
* 創作禁止
* サンプル生成禁止
* 改善案禁止
* 解説禁止
* JSONのみ返す
* Markdown禁止
* 前置き禁止
* 後書き禁止

返却形式:

{{
"rules":[
{{
"rule":"ルール名",
"status":"PASS or NG",
"reason":"理由"
}}
],
"overall":"PASS or NG"
}}

JSON以外は出力禁止
"""

```
response = requests.post(
    OLLAMA_URL,
    json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }
)

return response.json()["response"]
```
