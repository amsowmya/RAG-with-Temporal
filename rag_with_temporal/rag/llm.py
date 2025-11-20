import boto3
from rag_with_temporal.config.settings import BEDROCK_REGION, AWS_BEARER_TOKEN_BEDROCK, MODEL_ID, INTERFACE_PROFILE_ARN
import os

from dotenv import load_dotenv
load_dotenv()

os.environ['AWS_BEARER_TOKEN_BEDROCK'] = AWS_BEARER_TOKEN_BEDROCK


def ask_claude_45(question: str, context: str) -> str:
    client = boto3.client(
        "bedrock-runtime",
        region_name=BEDROCK_REGION
    )

    system_prompt = (
        "You are a helpful assistant. Answer only using the following context."
    )

    user_prompt = f"""
    Context: {context}
    Question: {question}
    """

    messages = [
        {
            "role": "user",
            "content": [{"text": user_prompt}]
        }
    ]

    response = client.converse(
        modelId=INTERFACE_PROFILE_ARN,
        system=[{"text": system_prompt}],
        messages=messages
    )

    return response["output"]["message"]["content"][0]["text"]



if __name__ == "__main__":
    result = ask_claude_45("What is my name?", "Hi, I am Sowmya, an AI Engineer from Bangalore.")
    print(result)