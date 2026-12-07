from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ec2_instance_type_describe_ec2_instance_limits_input import (
    Ec2InstanceTypeDescribeEc2InstanceLimitsInputOrStr,
)


class DescribeEc2InstanceLimitsInput(SdkBaseModel):
    ec2_instance_type: Optional[Ec2InstanceTypeDescribeEc2InstanceLimitsInputOrStr] = Field(
        default=UNSET, alias="EC2InstanceType"
    )
    """Name of an Amazon EC2 instance type that is supported in Amazon GameLift Servers. A fleet instance type
    determines the computing resources of each instance in the fleet, including CPU, memory, storage, and networking
    capacity. Do not specify a value for this parameter to retrieve limits for all instance types."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The name of a remote location to request instance limits for, in the form of an Amazon Web Services Region code
    such as us-west-2."""


class DescribeEc2InstanceLimitsInputDict(TypedDict):
    ec2_instance_type: NotRequired[Ec2InstanceTypeDescribeEc2InstanceLimitsInputOrStr]
    location: NotRequired[str]
