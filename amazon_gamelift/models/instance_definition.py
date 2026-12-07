from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_instance_definition import InstanceTypeInstanceDefinitionOrStr


class InstanceDefinition(SdkBaseModel):
    instance_type: InstanceTypeInstanceDefinitionOrStr = Field(alias="InstanceType")
    """An Amazon EC2 instance type designation."""

    weighted_capacity: Optional[str] = Field(default=UNSET, alias="WeightedCapacity")
    """Instance weighting that indicates how much this instance type contributes to the total capacity of a game server
    group. Instance weights are used by Amazon GameLift Servers FleetIQ to calculate the instance type's cost per unit
    hour and better identify the most cost-effective options. For detailed information on weighting instance capacity,
    see Instance Weighting in the Amazon Elastic Compute Cloud Auto Scaling User Guide. Default value is "1"."""


class InstanceDefinitionDict(TypedDict):
    instance_type: InstanceTypeInstanceDefinitionOrStr
    weighted_capacity: NotRequired[str]
