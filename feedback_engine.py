from __future__ import annotations
from typing import Any, Dict, Optional
from .llm_client import LlmClient
from .prompt_builder import SqlFeedbackRequest, build_feedback_messages


class SqlFeedbackEngine:

    def __init__(self, client: Optional[LlmClient] = None) -> None:
        self._client = client or LlmClient()

    def generate_feedback(self, request: SqlFeedbackRequest) -> Dict[str, Any]:
        if not request.question_text or not request.question_text.strip():
            raise ValueError("question_text is required")
        if not request.student_sql or not request.student_sql.strip():
            raise ValueError("student_sql is required")

        messages = build_feedback_messages(request)
        json_obj = self._client.generate_json_response(messages)

        feedback_text = (
            json_obj.get("feedbackText", "") if isinstance(json_obj, dict) else ""
        )
        if isinstance(feedback_text, str) and feedback_text.strip():
            feedback_text = feedback_text.strip()
        else:
            feedback_text = str(json_obj)

        sections = json_obj.get("sections") if isinstance(json_obj, dict) else None

        return {
            "feedbackText": feedback_text,
            "sections": sections,
            "rawModelResponse": json_obj,
        }


def generate_sql_feedback(
    *,
    question_text: str,
    student_sql: str,
    schema_description: Optional[str] = None,
    teacher_reference_sql: Optional[str] = None,
    expected_behavior: Optional[str] = None,
) -> Dict[str, Any]:

    engine = SqlFeedbackEngine()
    request = SqlFeedbackRequest(
        question_text=question_text,
        student_sql=student_sql,
        schema_description=schema_description,
        teacher_reference_sql=teacher_reference_sql,
        expected_behavior=expected_behavior,
    )
    return engine.generate_feedback(request)

