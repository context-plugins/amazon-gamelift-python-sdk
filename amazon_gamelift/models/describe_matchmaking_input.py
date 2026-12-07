from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeMatchmakingInput(SdkBaseModel):
    ticket_ids: list[str] = Field(alias="TicketIds")
    """A unique identifier for a matchmaking ticket. You can include up to 10 ID values."""


class DescribeMatchmakingInputDict(TypedDict):
    ticket_ids: list[str]
