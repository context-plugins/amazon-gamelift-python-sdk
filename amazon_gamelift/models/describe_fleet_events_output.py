from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict


class DescribeFleetEventsOutput(SdkBaseModel):
    events: Optional[list[Event]] = Field(default=UNSET, alias="Events")
    """A collection of objects containing event log entries for the specified fleet."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeFleetEventsOutputDict(TypedDict):
    events: NotRequired[list[EventDict]]
    next_token: NotRequired[str]
