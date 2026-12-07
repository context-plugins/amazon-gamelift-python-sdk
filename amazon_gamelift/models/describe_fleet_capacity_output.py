from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_capacity import FleetCapacity, FleetCapacityDict


class DescribeFleetCapacityOutput(SdkBaseModel):
    fleet_capacity: Optional[list[FleetCapacity]] = Field(default=UNSET, alias="FleetCapacity")
    """A collection of objects that contains capacity information for each requested fleet ID. Capacity objects are
    returned only for fleets that currently exist. Changes in desired instance value can take up to 1 minute to be
    reflected."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeFleetCapacityOutputDict(TypedDict):
    fleet_capacity: NotRequired[list[FleetCapacityDict]]
    next_token: NotRequired[str]
