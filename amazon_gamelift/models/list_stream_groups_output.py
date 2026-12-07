from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_group_summary import StreamGroupSummary, StreamGroupSummaryDict


class ListStreamGroupsOutput(SdkBaseModel):
    items: Optional[list[StreamGroupSummary]] = Field(default=UNSET, alias="Items")
    """A collection of Amazon GameLift Streams stream groups that are associated with the Amazon Web Services account in
    use. Each item includes stream group metadata and status, but doesn't include capacity information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that marks the start of the next sequential page of results. If an operation doesn't return a token,
    you've reached the end of the list."""


class ListStreamGroupsOutputDict(TypedDict):
    items: NotRequired[list[StreamGroupSummaryDict]]
    next_token: NotRequired[str]
