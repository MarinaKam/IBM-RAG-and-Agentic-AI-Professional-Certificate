OLLAMA_URL = "http://localhost:11434"

PARAMETERS = {
    "temperature": 0,     # greedy
    "num_predict": 256,   # MAX_NEW_TOKENS
}

# key = name in the UI, value = Ollama model tag (`ollama list`)
MODELS = {
    "qwen": "qwen2.5:14b",
    "gemma": "gemma3:4b",
}