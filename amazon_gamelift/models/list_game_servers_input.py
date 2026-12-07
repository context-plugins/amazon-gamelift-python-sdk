from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_order import SortOrderOrStr


class ListGameServersInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """An identifier for the game server group to retrieve a list of game servers from. Use either the name or ARN
    value."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="SortOrder")
    """Indicates how to sort the returned data based on game server registration timestamp. Use ASCENDING to retrieve
    oldest game servers first, or use DESCENDING to retrieve newest game servers first. If this parameter is left empty,
    game servers are returned in no particular order."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListGameServersInputDict(TypedDict):
    game_server_group_name: str
    sort_order: NotRequired[SortOrderOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
