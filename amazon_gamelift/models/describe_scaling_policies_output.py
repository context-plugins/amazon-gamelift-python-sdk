from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scaling_policy import ScalingPolicy, ScalingPolicyDict


class DescribeScalingPoliciesOutput(SdkBaseModel):
    scaling_policies: Optional[list[ScalingPolicy]] = Field(default=UNSET, alias="ScalingPolicies")
    """A collection of objects containing the scaling policies matching the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeScalingPoliciesOutputDict(TypedDict):
    scaling_policies: NotRequired[list[ScalingPolicyDict]]
    next_token: NotRequired[str]
