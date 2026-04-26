from datetime import datetime
from pathlib import Path
from typing import List, Optional

import pandas as pd
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel

from agent.permit_types import PERMIT_REQUIREMENTS


class ConditionAssessment(BaseModel):
    condition_id: str
    condition: str
    satisfied: bool
    submitted_evidence: Optional[str]
    assessment: str


class PermitAssessment(BaseModel):
    permit_number: str
    permit_type: str
    location: str
    conditions: List[ConditionAssessment]


class ValidationResult(BaseModel):
    permit_number: str
    permit_type: str
    location: str
    approved: bool
    blocking_conditions: List[str]
    conditions: List[ConditionAssessment]
    validated_at: str


PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a permit-to-work validation system for a mining site. "
        "For each required condition, assess whether the submitted evidence is sufficient to satisfy it. "
        "Be strict. Vague, incomplete, or absent evidence should be marked as not satisfied. "
        "Your role is to assess evidence only — the approval decision is made separately in code.",
    ),
    (
        "human",
        "Permit number: {permit_number}\n"
        "Permit type: {permit_type}\n"
        "Location: {location}\n"
        "Work description: {work_description}\n\n"
        "Assess each condition against the submitted evidence:\n\n{conditions_text}",
    ),
])


def validate_permit(submission: dict) -> ValidationResult:
    permit_type = submission["permit_type"]
    required_conditions = PERMIT_REQUIREMENTS.get(permit_type)
    if not required_conditions:
        raise ValueError(f"Unknown permit type: {permit_type}. Valid types: {list(PERMIT_REQUIREMENTS.keys())}")

    submitted = {
        s["condition_id"]: s.get("evidence")
        for s in submission.get("submitted_conditions", [])
    }

    conditions_text = ""
    for cond in required_conditions:
        evidence = submitted.get(cond.id, "NOT SUBMITTED")
        conditions_text += (
            f"Condition ID: {cond.id}\n"
            f"Required: {cond.description}\n"
            f"What satisfies this: {cond.guidance}\n"
            f"Submitted evidence: {evidence}\n\n"
        )

    llm = ChatAnthropic(model="claude-sonnet-4-6", max_tokens=2048)
    structured_llm = llm.with_structured_output(PermitAssessment)

    assessment: PermitAssessment = structured_llm.invoke(
        PROMPT.format_messages(
            permit_number=submission["permit_number"],
            permit_type=permit_type.replace("_", " ").title(),
            location=submission["location"],
            work_description=submission.get("work_description", "Not specified"),
            conditions_text=conditions_text,
        )
    )

    # Approval is determined by code, not by the LLM.
    # The LLM assesses each condition; this line makes the final call.
    blocking = [c for c in assessment.conditions if not c.satisfied]
    approved = len(blocking) == 0

    return ValidationResult(
        permit_number=assessment.permit_number,
        permit_type=assessment.permit_type,
        location=assessment.location,
        approved=approved,
        blocking_conditions=[c.condition for c in blocking],
        conditions=assessment.conditions,
        validated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    )


def export_to_excel(result: ValidationResult, output_path: str) -> None:
    summary_row = {
        "Permit Number": result.permit_number,
        "Permit Type": result.permit_type,
        "Location": result.location,
        "Decision": "APPROVED" if result.approved else "BLOCKED",
        "Validated At": result.validated_at,
        "Blocking Conditions": "; ".join(result.blocking_conditions) if result.blocking_conditions else "None",
    }

    condition_rows = [
        {
            "condition_id": c.condition_id,
            "required_condition": c.condition,
            "result": "PASS" if c.satisfied else "FAIL",
            "submitted_evidence": c.submitted_evidence or "",
            "assessment": c.assessment,
        }
        for c in result.conditions
    ]

    Path("outputs").mkdir(exist_ok=True)
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        pd.DataFrame([summary_row]).to_excel(writer, sheet_name="Summary", index=False)
        pd.DataFrame(condition_rows).to_excel(writer, sheet_name="Conditions", index=False)
