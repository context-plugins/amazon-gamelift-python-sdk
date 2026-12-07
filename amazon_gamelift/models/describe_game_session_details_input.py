from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeGameSessionDetailsInput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet to retrieve all game sessions active on the fleet. You can use either the fleet
    ID or ARN value."""

    game_session_id: Optional[str] = Field(default=UNSET, alias="GameSessionId")
    """An identifier for the game session that is unique across all regions to retrieve. The value is always a full ARN
    in the following format: For Home Region game session - arn:aws:gamelift:::gamesession//. For Remote Location game
    session - arn:aws:gamelift:::gamesession///."""

    alias_id: Optional[str] = Field(default=UNSET, alias="AliasId")
    """A unique identifier for the alias associated with the fleet to retrieve all game sessions for. You can use either
    the alias ID or ARN value."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """A fleet location to get game session details for. You can specify a fleet's home Region or a remote location. Use
    the Amazon Web Services Region code format, such as us-west-2."""

    status_filter: Optional[str] = Field(default=UNSET, alias="StatusFilter")
    """Game session status to filter results on. Possible game session statuses include ACTIVE, TERMINATED, ACTIVATING
    and TERMINATING (the last two are transitory)."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class DescribeGameSessionDetailsInputDict(TypedDict):
    fleet_id: NotRequired[str]
    game_session_id: NotRequired[str]
    alias_id: NotRequired[str]
    location: NotRequired[str]
    status_filter: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
