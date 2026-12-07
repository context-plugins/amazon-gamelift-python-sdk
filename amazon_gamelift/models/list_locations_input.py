from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.filter import FilterOrStr


class ListLocationsInput(SdkBaseModel):
    filters: Optional[list[FilterOrStr]] = Field(default=UNSET, alias="Filters")
    """Filters the list for AWS or CUSTOM locations. Use this parameter to narrow down results to only Amazon Web
    Services-managed locations (Amazon EC2 or container) or only your custom locations (such as an Amazon GameLift
    Servers Anywhere fleet)."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListLocationsInputDict(TypedDict):
    filters: NotRequired[list[FilterOrStr]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
