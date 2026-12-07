from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_attributes import FleetAttributes, FleetAttributesDict


class DescribeFleetAttributesOutput(SdkBaseModel):
    fleet_attributes: Optional[list[FleetAttributes]] = Field(default=UNSET, alias="FleetAttributes")
    """A collection of objects containing attribute metadata for each requested fleet ID. Attribute objects are returned
    only for fleets that currently exist."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeFleetAttributesOutputDict(TypedDict):
    fleet_attributes: NotRequired[list[FleetAttributesDict]]
    next_token: NotRequired[str]
