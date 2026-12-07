from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ec2_instance_type_ec2_instance_limit import Ec2InstanceTypeEc2InstanceLimitOrStr


class Ec2InstanceLimit(SdkBaseModel):
    ec2_instance_type: Optional[Ec2InstanceTypeEc2InstanceLimitOrStr] = Field(default=UNSET, alias="EC2InstanceType")
    """The name of an Amazon EC2 instance type. See Amazon Elastic Compute Cloud Instance Types for detailed
    descriptions."""

    current_instances: Optional[int] = Field(default=UNSET, alias="CurrentInstances")
    """The number of instances for the specified type and location that are currently being used by the Amazon Web
    Services account."""

    instance_limit: Optional[int] = Field(default=UNSET, alias="InstanceLimit")
    """The number of instances that is allowed for the specified instance type and location."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """An Amazon Web Services Region code, such as us-west-2."""


class Ec2InstanceLimitDict(TypedDict):
    ec2_instance_type: NotRequired[Ec2InstanceTypeEc2InstanceLimitOrStr]
    current_instances: NotRequired[int]
    instance_limit: NotRequired[int]
    location: NotRequired[str]
