from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matchmaking_ticket import MatchmakingTicket, MatchmakingTicketDict


class StartMatchBackfillOutput(SdkBaseModel):
    matchmaking_ticket: Optional[MatchmakingTicket] = Field(default=UNSET, alias="MatchmakingTicket")


class StartMatchBackfillOutputDict(TypedDict):
    matchmaking_ticket: NotRequired[MatchmakingTicketDict]
