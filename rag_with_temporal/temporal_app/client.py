from temporalio.client import Client
from rag_with_temporal.temporal_app.workflow import RAGWorkflow


async def main():
    client = await Client.connect("localhost:7233")

    result = await client.start_workflow(
        RAGWorkflow.run,
        args = [
        "/Users/smanjunatha/Documents/Work/Temporal_Workspace/RAG_with_temporal/docs/Sowmya_AM_Resume.pdf",
        "Give me a summary of the document"],
        id="rag-workflow-002",
        task_queue="rag-task-queue"
    )

    answer = await result.result()
    print("ANSWER: ", answer)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())