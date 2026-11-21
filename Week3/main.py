# main.py

import os

from dotenv import load_dotenv
from llm_client import GeminiProvider, LLMClient
from mongo_logger import MongoLogger


# Load environment variables
load_dotenv(override=True)


print("================================")
print("     WEEK 3: LLM MONITORING")
print("================================")

logger = None

try:

    # Get Gemini API key
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found in .env")

    # Connect to MongoDB
    logger = MongoLogger()

    print("MongoDB connected successfully!")

    # Select Gemini provider
    provider = GeminiProvider(api_key)

    # Create common client
    client = LLMClient(provider, logger)

    # Get user prompt
    prompt = input("\nEnter your question: ")

    # Generate response
    answer = client.generate(prompt)

    print("\n========== AI RESPONSE ==========")

    print(answer)

    print("\n========== COMPLETED ==========")

except Exception as error:

    print("\nApplication error:", error)

finally:

    if logger is not None:
        logger.close()