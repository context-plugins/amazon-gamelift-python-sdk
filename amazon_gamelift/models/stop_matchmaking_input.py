from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopMatchmakingInput(SdkBaseModel):
    ticket_id: str = Field(alias="TicketId")
    """A unique identifier for a matchmaking ticket."""


class StopMatchmakingInputDict(TypedDict):
    ticket_id: str
