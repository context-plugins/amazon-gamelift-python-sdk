from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFleetUtilizationInput(SdkBaseModel):
    fleet_ids: Optional[list[str]] = Field(default=UNSET, alias="FleetIds")
    """A unique identifier for the fleet to retrieve utilization data for. You can use either the fleet ID or ARN value.
    To retrieve attributes for all current fleets, do not include this parameter."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages. This parameter is ignored when the request specifies one or a list of fleet IDs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value. This parameter
    is ignored when the request specifies one or a list of fleet IDs."""


class DescribeFleetUtilizationInputDict(TypedDict):
    fleet_ids: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
