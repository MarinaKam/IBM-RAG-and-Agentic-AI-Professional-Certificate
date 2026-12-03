# GenAI Flask App — model comparison chat

Course 1, Module 3 lab of the IBM RAG and Agentic AI certificate:
"Hands-on with GenAI: Choosing the Right Model for Your Application".

The original lab runs on IBM watsonx.ai. This version runs the same app on
local models through Ollama.

## What it does

A customer-support assistant. A customer message goes to the selected model,
which returns structured JSON:

```json
{ "summary": "...", "sentiment": 15, "response": "...", "duration": 2.41 }
```

The same message can be sent to different models to compare speed, answer
quality and reliability (does the model return valid JSON).

## How a request flows

```
browser (script.js)  POST /generate {message, model}
  -> app.py           validate input (400), time the call
  -> model.py         prompt = system + format instructions + user message
                      chain = template | ChatOllama | JsonOutputParser
  -> Ollama           returns a JSON string
  -> JsonOutputParser string -> dict
  -> app.py           + duration -> JSON response (500 on any error)
```

## Files

| File | Role |
|---|---|
| `config.py` | Ollama URL, generation parameters, model list |
| `model.py` | `AIResponse` schema, prompt template, LangChain chain |
| `app.py` | Flask routes: `/` renders the chat, `/generate` calls the model |
| `llm_test.py` | Sanity check: runs every model once without Flask |
| `capital.py` | First single model call |
| `templates/index.html` | Lab UI; the model list comes from `config.MODELS` |
| `static/` | Lab CSS and JS (from the lab gists, default model line edited) |

## Run

Dependencies live in the shared `.venv` at the repository root. Ollama must be
running with the models from `config.py` pulled.

```bash
.venv/bin/python genai_flask_app/llm_test.py
.venv/bin/python genai_flask_app/app.py
```

Then open http://127.0.0.1:5000.

## Changes from the original lab

- `ChatOllama` instead of `ModelInference` / `ChatWatsonx`.
- One `ChatPromptTemplate` with system/user roles instead of three
  model-specific templates with special tokens: Ollama applies each model's
  chat template itself.
- `temperature=0` and `num_predict` instead of `DECODING_METHOD: greedy` and
  `MAX_NEW_TOKENS`.
- Models: `qwen2.5:14b` and `gemma3:4b` instead of Llama, Granite and Mistral.

## Key ideas

- `JsonOutputParser` works on both ends of the chain: before the model,
  `get_format_instructions()` turns the Pydantic schema into prompt text;
  after the model, the parser turns the returned string into a dict.
- The schema in the prompt is a request, not a guarantee. A small model can
  return invalid JSON, which surfaces as a 500 error.
- The JSON keys sent by `script.js` (`message`, `model`) are the API contract
  with `app.py`; both sides must use the same names.
