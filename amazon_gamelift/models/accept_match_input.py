from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.acceptance_type import AcceptanceTypeOrStr


class AcceptMatchInput(SdkBaseModel):
    ticket_id: str = Field(alias="TicketId")
    """A unique identifier for a matchmaking ticket. The ticket must be in status REQUIRES_ACCEPTANCE; otherwise this
    request will fail."""

    player_ids: list[str] = Field(alias="PlayerIds")
    """A unique identifier for a player delivering the response. This parameter can include one or multiple player
    IDs."""

    acceptance_type: AcceptanceTypeOrStr = Field(alias="AcceptanceType")
    """Player response to the proposed match."""


class AcceptMatchInputDict(TypedDict):
    ticket_id: str
    player_ids: list[str]
    acceptance_type: AcceptanceTypeOrStr
