from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_capacity import FleetCapacity, FleetCapacityDict


class DescribeFleetLocationCapacityOutput(SdkBaseModel):
    fleet_capacity: Optional[FleetCapacity] = Field(default=UNSET, alias="FleetCapacity")


class DescribeFleetLocationCapacityOutputDict(TypedDict):
    fleet_capacity: NotRequired[FleetCapacityDict]
