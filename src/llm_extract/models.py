from typing import Literal

from pydantic import BaseModel, Field

IssueType = Literal[
    "payment_pending",
    "double_charge",
    "wrong_item",
    "damaged_item",
    "not_delivered",
    "refund_request",
]

Urgency = Literal["low", "medium", "high"]


class EmailExtraction(BaseModel):
    """Structured data extracted from one customer support email."""

    order_id: str | None = Field(
        description=(
            "The order number, digits only (e.g. '#100045', 'order no 100045' "
            "and 'ORD-100045' all become '100045'). None if the email has no order number."
        )
    )
    issue_type: IssueType = Field(
        description="The customer's problem. If there are two, pick the more serious (higher-urgency) one."
    )
    urgency: Urgency = Field(
        description=(
            "high: money taken wrongly or a hard deadline (gift, event); "
            "medium: wrong or damaged item, or late delivery without a deadline; "
            "low: questions or minor issues."
        )
    )
    summary: str = Field(description="One sentence describing the problem.")
