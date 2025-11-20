from temporalio.client import Client
from temporalio.worker import Worker

from rag_with_temporal.temporal_app.workflow import RAGWorkflow
from rag_with_temporal.temporal_app import activities


async def main():
    client = await Client.connect("localhost:7233")

    worker = Worker(
        client,
        task_queue="rag-task-queue",
        workflows=[RAGWorkflow],
        activities=[
            activities.load_pdf_activity,
            activities.chunk_activity,
            activities.store_activity,
            activities.retrieve_activity,
            activities.answer_activity
        ]
    )

    await worker.run() 


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())