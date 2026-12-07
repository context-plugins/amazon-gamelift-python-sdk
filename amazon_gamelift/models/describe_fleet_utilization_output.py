from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_utilization import FleetUtilization, FleetUtilizationDict


class DescribeFleetUtilizationOutput(SdkBaseModel):
    fleet_utilization: Optional[list[FleetUtilization]] = Field(default=UNSET, alias="FleetUtilization")
    """A collection of objects containing utilization information for each requested fleet ID. Utilization objects are
    returned only for fleets that currently exist."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeFleetUtilizationOutputDict(TypedDict):
    fleet_utilization: NotRequired[list[FleetUtilizationDict]]
    next_token: NotRequired[str]
