from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_session_summary import StreamSessionSummary, StreamSessionSummaryDict


class ListStreamSessionsByAccountOutput(SdkBaseModel):
    items: Optional[list[StreamSessionSummary]] = Field(default=UNSET, alias="Items")
    """A collection of Amazon GameLift Streams stream sessions that are associated with a stream group and returned in
    response to a list request. Each item includes stream session metadata and status."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that marks the start of the next sequential page of results. If an operation doesn't return a token,
    you've reached the end of the list."""


class ListStreamSessionsByAccountOutputDict(TypedDict):
    items: NotRequired[list[StreamSessionSummaryDict]]
    next_token: NotRequired[str]
