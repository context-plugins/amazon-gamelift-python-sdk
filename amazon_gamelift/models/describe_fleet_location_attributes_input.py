from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFleetLocationAttributesInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to retrieve remote locations for. You can use either the fleet ID or ARN
    value."""

    locations: Optional[list[str]] = Field(default=UNSET, alias="Locations")
    """A list of fleet locations to retrieve information for. Specify locations in the form of an Amazon Web Services
    Region code, such as us-west-2."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages. This limit is not currently enforced."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class DescribeFleetLocationAttributesInputDict(TypedDict):
    fleet_id: str
    locations: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
