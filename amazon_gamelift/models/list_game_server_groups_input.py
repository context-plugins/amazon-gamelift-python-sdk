from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListGameServerGroupsInput(SdkBaseModel):
    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The game server groups' limit."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class ListGameServerGroupsInputDict(TypedDict):
    limit: NotRequired[int]
    next_token: NotRequired[str]
