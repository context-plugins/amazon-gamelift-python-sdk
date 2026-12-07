from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_url_summary import StreamUrlSummary, StreamUrlSummaryDict


class ListStreamUrlsOutput(SdkBaseModel):
    items: Optional[list[StreamUrlSummary]] = Field(default=UNSET, alias="Items")
    """A collection of stream URL summaries. Each summary includes the identity, status, and usage of the stream URL,
    but not its full configuration."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that marks the start of the next sequential page of results. If an operation doesn't return a token,
    you've reached the end of the list."""


class ListStreamUrlsOutputDict(TypedDict):
    items: NotRequired[list[StreamUrlSummaryDict]]
    next_token: NotRequired[str]
