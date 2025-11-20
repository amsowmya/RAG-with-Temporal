import os
from pinecone import Pinecone
from pinecone import ServerlessSpec
from langchain_aws import BedrockEmbeddings
from langchain_pinecone import PineconeVectorStore

from rag_with_temporal.config.settings import (
    PINECONE_API_KEY,
    PINECONE_INDEX_NAME,
    BEDROCK_REGION,
    EMBEDDING_MODEL_ID
)

os.environ['PINECONE_API_KEY'] = PINECONE_API_KEY


def init_pinecone():
    return Pinecone(api_key=PINECONE_API_KEY)

def store_chunks(chunks: list[str]):
    pc = init_pinecone()

    # Create embeddings model
    embeddings = BedrockEmbeddings(
        model_id=EMBEDDING_MODEL_ID,
        region_name=BEDROCK_REGION
    )

    print("==============")
    print(pc.list_indexes().names())

    # Ensure index exists
    if PINECONE_INDEX_NAME not in pc.list_indexes().names():
        pc.create_index(
            name=PINECONE_INDEX_NAME,
            dimension=embeddings.embed_query("hello").__len__(),
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1")
        )

    # Connect to index
    index = pc.Index(PINECONE_INDEX_NAME)

    # Store vectors using LangChain wrapper
    PineconeVectorStore.from_texts(
        texts=chunks,
        embedding=embeddings,
        index_name=PINECONE_INDEX_NAME
    )


def retrieve_context(query: str, k=4) -> str:
    pc = init_pinecone()

    embeddings = BedrockEmbeddings(
        model_id=EMBEDDING_MODEL_ID,
        region_name=BEDROCK_REGION
    )

    vectorstore = PineconeVectorStore.from_existing_index(
        index_name=PINECONE_INDEX_NAME,
        embedding=embeddings
    )

    docs = vectorstore.similarity_search(query, k=k)

    return "\n\n".join([d.page_content for d in docs])


if __name__ == "__main__":
    # store_chunks(["hi, i am sowmya", "I am an AI Engineer"])
    result = retrieve_context("Who is Sowmya?")
    print(result)
    # init_pinecone()