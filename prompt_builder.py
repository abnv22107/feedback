from __future__ import annotations
from dataclasses import dataclass
from typing import List, Optional
from .llm_client import ChatMessage, Role

@dataclass
class SqlFeedbackRequest:
    question_text: str
    student_sql: str
    schema_description: Optional[str] = None
    teacher_reference_sql: Optional[str] = None
    expected_behavior: Optional[str] = None


def build_feedback_messages(input: SqlFeedbackRequest) -> List[ChatMessage]:
    system_content = "\n".join(
        [
            "You are an expert SQL tutor who gives personalized, constructive feedback on student SQL queries.",
            "You receive:",
            "- The teacher's question describing the task.",
            "- The student's SQL answer.",                                                                                     
            "- Optionally: schema description, teacher reference SQL, and expected behavior.",
            "",
            "Your goals:",
            "- Always provide feedback for the student's query, even if it is correct.",
            "- Judge whether the student's query is likely correct given the question and context.",
            "- Explain clearly what the student did WELL, not just what is wrong.",
            "- Identify specific issues in the SQL (logic, joins, filters, aggregation, performance, style).",
            "- Give concrete, step-by-step suggestions for improvement without simply dumping a full solution (unless it's trivial or clearly allowed).",
            "- Adapt explanation depth and tone to the student's level.",
            "- Avoid generic boilerplate text. Always reference specific parts of the question and the student's query.",
            "",
            "Output format:",
            "- Respond with a single JSON object, NO extra text and NO markdown, matching exactly this shape:",
            "{",
            '  "feedbackText": string,',
            '  "sections": {',
            '    "overview"?: string,',
            '    "strengths"?: string,',
            '    "issues"?: string,',
            '    "suggestions"?: string,',
            '    "extraTips"?: string',
            "  }",
            "}",
            "",
            "Constraints:",
            "- The feedback must be detailed and personalized for THIS submission.",
            "- Do not include fields other than feedbackText and sections.",
            "- Do not include the full ideal solution unless it is truly necessary; prefer hints and partial guidance.",
            "- If important context like schema or reference SQL is missing, call that out explicitly and reason based on what you have.",
        ]
    )

    user_lines = [
        "Teacher question:",
        input.question_text.strip(),
        "",
        "Student SQL:",
        input.student_sql.strip(),
        "",
        "Schema description (may be empty):",
        (input.schema_description or "Not provided").strip(),
        "",
        "Teacher reference SQL (may be empty):",
        (input.teacher_reference_sql or "Not provided").strip(),
        "",
        "Expected behavior (may be empty):",
        (input.expected_behavior or "Not provided").strip(),
        "",
        "Now produce the JSON feedback object as described.",
    ]

    return [
        ChatMessage(role="system", content=system_content),
        ChatMessage(role="user", content="\n".join(user_lines)),
    ]

