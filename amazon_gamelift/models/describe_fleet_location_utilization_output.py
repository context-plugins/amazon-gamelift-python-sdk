from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_utilization import FleetUtilization, FleetUtilizationDict


class DescribeFleetLocationUtilizationOutput(SdkBaseModel):
    fleet_utilization: Optional[FleetUtilization] = Field(default=UNSET, alias="FleetUtilization")


class DescribeFleetLocationUtilizationOutputDict(TypedDict):
    fleet_utilization: NotRequired[FleetUtilizationDict]
