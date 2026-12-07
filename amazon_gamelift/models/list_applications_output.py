from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_summary import ApplicationSummary, ApplicationSummaryDict


class ListApplicationsOutput(SdkBaseModel):
    items: Optional[list[ApplicationSummary]] = Field(default=UNSET, alias="Items")
    """A collection of Amazon GameLift Streams applications that are associated with the Amazon Web Services account in
    use. Each item includes application metadata and status."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that marks the start of the next sequential page of results. If an operation doesn't return a token,
    you've reached the end of the list."""


class ListApplicationsOutputDict(TypedDict):
    items: NotRequired[list[ApplicationSummaryDict]]
    next_token: NotRequired[str]
