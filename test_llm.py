import os
from dotenv import load_dotenv
from src.agent_traccrop.llm import llm

load_dotenv()

def main():
    print(f"Testing LLM connection...")
    print(f"  Model   : {llm.model_name}")
    print(f"  Base URL: {llm.openai_api_base}")

    try:
        response = llm.invoke("Reply with 'OK' and nothing else.")
        print(f"\nSUCCESS! AI Response: {response.content}")
    except Exception as e:
        print(f"\nFAILED! Error: {e}")
        raise SystemExit(1)

if __name__ == "__main__":
    main()
