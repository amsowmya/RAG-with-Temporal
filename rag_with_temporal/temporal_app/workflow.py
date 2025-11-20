from temporalio import workflow
from datetime import timedelta

with workflow.unsafe.imports_passed_through():
    from rag_with_temporal.temporal_app.activities import (
    load_pdf_activity,
    chunk_activity,
    store_activity,
    retrieve_activity,
    answer_activity
    )
    from rag_with_temporal.temporal_app.shared import AnswerInput 


@workflow.defn
class RAGWorkflow:
    @workflow.run
    async def run(self, pdf_path: str, question: str) -> str:
        text = await workflow.execute_activity(
            load_pdf_activity,
            pdf_path,
            schedule_to_close_timeout=timedelta(seconds=30)
        )

        chunks = await workflow.execute_activity(
            chunk_activity,
            text,
            schedule_to_close_timeout=timedelta(seconds=30)
        )

        await workflow.execute_activity(
            store_activity,
            chunks,
            schedule_to_close_timeout=timedelta(seconds=30)
        )

        context = await workflow.execute_activity(
            retrieve_activity,
            question,
            schedule_to_close_timeout=timedelta(seconds=30)
        )

        answer = await workflow.execute_activity(
            answer_activity,
            arg = AnswerInput(question=question, context=context),
            schedule_to_close_timeout=timedelta(seconds=30)
        )

        return answer 
    