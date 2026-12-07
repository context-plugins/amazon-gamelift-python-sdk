from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_fleet import ContainerFleet, ContainerFleetDict


class CreateContainerFleetOutput(SdkBaseModel):
    container_fleet: Optional[ContainerFleet] = Field(default=UNSET, alias="ContainerFleet")


class CreateContainerFleetOutputDict(TypedDict):
    container_fleet: NotRequired[ContainerFleetDict]
