from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFleetsOutput(SdkBaseModel):
    fleet_ids: Optional[list[str]] = Field(default=UNSET, alias="FleetIds")
    """A set of fleet IDs that match the list request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListFleetsOutputDict(TypedDict):
    fleet_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
