from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeGameServerInstancesInput(SdkBaseModel):
    game_server_group_name: str = Field(alias="GameServerGroupName")
    """A unique identifier for the game server group. Use either the name or ARN value."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The Amazon EC2 instance IDs that you want to retrieve status on. Amazon EC2 instance IDs use a 17-character
    format, for example: i-1234567890abcdef0. To retrieve all instances in the game server group, leave this parameter
    empty."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class DescribeGameServerInstancesInputDict(TypedDict):
    game_server_group_name: str
    instance_ids: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
