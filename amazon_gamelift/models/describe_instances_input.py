from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeInstancesInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to retrieve instance information for. You can use either the fleet ID or ARN
    value."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """A unique identifier for an instance to retrieve. Specify an instance ID or leave blank to retrieve all instances
    in the fleet."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The name of a location to retrieve instance information for, in the form of an Amazon Web Services Region code
    such as us-west-2."""


class DescribeInstancesInputDict(TypedDict):
    fleet_id: str
    instance_id: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
    location: NotRequired[str]
