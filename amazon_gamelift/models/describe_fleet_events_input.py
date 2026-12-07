from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeFleetEventsInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to get event logs for. You can use either the fleet ID or ARN value."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The earliest date to retrieve event logs for. If no start time is specified, this call returns entries starting
    from when the fleet was created to the specified end time. Format is a number expressed in Unix time as milliseconds
    (ex: "1469498468.057")."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The most recent date to retrieve event logs for. If no end time is specified, this call returns entries from the
    specified start time up to the present. Format is a number expressed in Unix time as milliseconds (ex:
    "1469498468.057")."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class DescribeFleetEventsInputDict(TypedDict):
    fleet_id: str
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    limit: NotRequired[int]
    next_token: NotRequired[str]
