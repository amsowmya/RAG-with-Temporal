import os 
from dotenv import load_dotenv

load_dotenv()


PINECONE_API_KEY = os.getenv('PINECONE_API_KEY')
PINECONE_INDEX_NAME = os.getenv('PINECONE_INDEX_NAME', 'semantic-rag-index')
BEDROCK_REGION = os.getenv('BEDROCK_REGION')
INTERFACE_PROFILE_ARN = os.getenv('INTERFACE_PROFILE_ARN')
MODEL_ID = os.getenv('MODEL_ID')
AWS_BEARER_TOKEN_BEDROCK = os.getenv('AWS_BEARER_TOKEN_BEDROCK')
EMBEDDING_MODEL_ID = os.getenv('EMBEDDING_MODEL_ID')