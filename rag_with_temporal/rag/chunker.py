from langchain_experimental.text_splitter import SemanticChunker
from langchain_aws import BedrockEmbeddings
from rag_with_temporal.config.settings import BEDROCK_REGION


def semantic_chunk_text(text: str):
    embeddings = BedrockEmbeddings(
        model_id="amazon.titan-embed-text-v2:0",
        region_name=BEDROCK_REGION
    )

    splitter = SemanticChunker(
        embeddings=embeddings,
        breakpoint_threshold_type="percentile"
    )

    return splitter.split_text(text)