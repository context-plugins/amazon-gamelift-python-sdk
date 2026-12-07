from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location_model import LocationModel, LocationModelDict


class ListLocationsOutput(SdkBaseModel):
    locations: Optional[list[LocationModel]] = Field(default=UNSET, alias="Locations")
    """A collection of locations, including both Amazon Web Services and custom locations. Each location includes a name
    and ping beacon information that can be used to measure network latency between player devices and the location."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListLocationsOutputDict(TypedDict):
    locations: NotRequired[list[LocationModelDict]]
    next_token: NotRequired[str]
