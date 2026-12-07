from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_filter import StatusFilterOrStr


class DescribeScalingPoliciesInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet for which to retrieve scaling policies. You can use either the fleet ID or ARN
    value."""

    status_filter: Optional[StatusFilterOrStr] = Field(default=UNSET, alias="StatusFilter")
    """Scaling policy status to filter results on. A scaling policy is only in force when in an ACTIVE status. ACTIVE --
    The scaling policy is currently in force. UPDATEREQUESTED -- A request to update the scaling policy has been
    received. UPDATING -- A change is being made to the scaling policy. DELETEREQUESTED -- A request to delete the
    scaling policy has been received. DELETING -- The scaling policy is being deleted. DELETED -- The scaling policy has
    been deleted. ERROR -- An error occurred in creating the policy. It should be removed and recreated."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location. If you don't specify this value, the response contains the scaling policies of every location
    in the fleet."""


class DescribeScalingPoliciesInputDict(TypedDict):
    fleet_id: str
    status_filter: NotRequired[StatusFilterOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
    location: NotRequired[str]
