from temporalio import activity
from rag_with_temporal.rag.loaders import load_pdf_text
from rag_with_temporal.rag.chunker import semantic_chunk_text
from rag_with_temporal.rag.vectorstore import store_chunks, retrieve_context
from rag_with_temporal.rag.llm import ask_claude_45
from rag_with_temporal.temporal_app.shared import AnswerInput


@activity.defn
async def load_pdf_activity(pdf_path: str) -> str:
    return load_pdf_text(pdf_path)

@activity.defn
async def chunk_activity(text: str) -> list[str]:
    return semantic_chunk_text(text)

@activity.defn
async def store_activity(chunks: list[str]):
    store_chunks(chunks)
    return "OK"

@activity.defn
async def retrieve_activity(query: str) -> str:
    return retrieve_context(query)

@activity.defn
async def answer_activity(data: AnswerInput) -> str:
    return ask_claude_45(data.question, data.context)