from config import MODELS
from model import get_ai_response

for name in MODELS:
    result = get_ai_response(
        name,
        "You are an AI assistant helping with customer inquiries.",
        "My order arrived broken and support ignores my emails.",
    )
    print(f"\n{name}: {result}")