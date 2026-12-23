import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

# Use ChatOpenAI pointing to NVIDIA NIM's OpenAI-compatible endpoint.
llm = ChatOpenAI(
    model=os.getenv("MODEL_NAME", "meta/llama-3.1-70b-instruct"),
    base_url=os.getenv("NVIDIA_BASE_URL", "https://integrate.api.nvidia.com/v1"),
    api_key=os.getenv("NVIDIA_API_KEY"),
    temperature=0,
    timeout=15,
)