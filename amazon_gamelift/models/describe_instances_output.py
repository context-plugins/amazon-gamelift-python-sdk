from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance import Instance, InstanceDict


class DescribeInstancesOutput(SdkBaseModel):
    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """A collection of objects containing properties for each instance returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeInstancesOutputDict(TypedDict):
    instances: NotRequired[list[InstanceDict]]
    next_token: NotRequired[str]
