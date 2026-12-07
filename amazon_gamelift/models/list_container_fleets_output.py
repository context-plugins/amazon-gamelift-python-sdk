from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_fleet import ContainerFleet, ContainerFleetDict


class ListContainerFleetsOutput(SdkBaseModel):
    container_fleets: Optional[list[ContainerFleet]] = Field(default=UNSET, alias="ContainerFleets")
    """A collection of container fleet objects for all fleets that match the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListContainerFleetsOutputDict(TypedDict):
    container_fleets: NotRequired[list[ContainerFleetDict]]
    next_token: NotRequired[str]
