from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

from config import MODELS, OLLAMA_URL, PARAMETERS

class AIResponse(BaseModel):
    summary: str = Field(description="Summary of the user's message")
    sentiment: int = Field(description="Sentiment score from 0 (negative) to 100 (positive)")
    response: str = Field(description="Suggested response to the user")

json_parser = JsonOutputParser(pydantic_object=AIResponse)

template = ChatPromptTemplate.from_messages([
    ("system", "{system_prompt}\n{format_prompt}"),
    ("user", "{user_prompt}"),
])

llms = {
    name: ChatOllama(model=tag, base_url=OLLAMA_URL, **PARAMETERS)
    for name, tag in MODELS.items()
}

def get_ai_response(model_name, system_prompt, user_prompt):
    chain = template | llms[model_name] | json_parser
    return chain.invoke({
        "system_prompt": system_prompt,
        "user_prompt": user_prompt,
        "format_prompt": json_parser.get_format_instructions()
    })