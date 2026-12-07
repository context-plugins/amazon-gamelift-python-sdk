from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SearchGameSessionsInput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet to search for active game sessions. You can use either the fleet ID or ARN
    value. Each request must reference either a fleet ID or alias ID, but not both."""

    alias_id: Optional[str] = Field(default=UNSET, alias="AliasId")
    """A unique identifier for the alias associated with the fleet to search for active game sessions. You can use
    either the alias ID or ARN value. Each request must reference either a fleet ID or alias ID, but not both."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """A fleet location to search for game sessions. You can specify a fleet's home Region or a remote location. Use the
    Amazon Web Services Region code format, such as us-west-2."""

    filter_expression: Optional[str] = Field(default=UNSET, alias="FilterExpression")
    """String containing the search criteria for the session search. If no filter expression is included, the request
    returns results for all game sessions in the fleet that are in ACTIVE status. A filter expression can contain one or
    multiple conditions. Each condition consists of the following: Operand -- Name of a game session attribute. Valid
    values are gameSessionName, gameSessionId, gameSessionProperties, maximumSessions, creationTimeMillis,
    playerSessionCount, hasAvailablePlayerSessions. Comparator -- Valid comparators are: =, <>, , >, , >=. Value --
    Value to be searched for. Values may be num"""

    sort_expression: Optional[str] = Field(default=UNSET, alias="SortExpression")
    """Instructions on how to sort the search results. If no sort expression is included, the request returns results in
    random order. A sort expression consists of the following elements: Operand -- Name of a game session attribute.
    Valid values are gameSessionName, gameSessionId, gameSessionProperties, maximumSessions, creationTimeMillis,
    playerSessionCount, hasAvailablePlayerSessions. Order -- Valid sort orders are ASC (ascending) and DESC
    (descending). For example, this sort expression returns the oldest active sessions first: "SortExpression":
    "creationTimeMillis ASC". Results with a null value"""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages. The maximum number of results returned is 20, even if this value is not set or is set higher than 20."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class SearchGameSessionsInputDict(TypedDict):
    fleet_id: NotRequired[str]
    alias_id: NotRequired[str]
    location: NotRequired[str]
    filter_expression: NotRequired[str]
    sort_expression: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
