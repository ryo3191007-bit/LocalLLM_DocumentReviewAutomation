from ollama_agent import ask_llm
from json_runner import run_command

user_input = input("指示を入力してください: ")

json_command = ask_llm(user_input)

print("\nLLM出力:")
print(json_command)

result = run_command(json_command)

print("\n実行結果:")
print(result)