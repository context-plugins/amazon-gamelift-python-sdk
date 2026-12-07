from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_limit import Ec2InstanceLimit, Ec2InstanceLimitDict


class DescribeEc2InstanceLimitsOutput(SdkBaseModel):
    ec2_instance_limits: Optional[list[Ec2InstanceLimit]] = Field(default=UNSET, alias="EC2InstanceLimits")
    """The maximum number of instances for the specified instance type."""


class DescribeEc2InstanceLimitsOutputDict(TypedDict):
    ec2_instance_limits: NotRequired[list[Ec2InstanceLimitDict]]
