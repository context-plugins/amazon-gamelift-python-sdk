from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matchmaking_ticket import MatchmakingTicket, MatchmakingTicketDict


class DescribeMatchmakingOutput(SdkBaseModel):
    ticket_list: Optional[list[MatchmakingTicket]] = Field(default=UNSET, alias="TicketList")
    """A collection of existing matchmaking ticket objects matching the request."""


class DescribeMatchmakingOutputDict(TypedDict):
    ticket_list: NotRequired[list[MatchmakingTicketDict]]
