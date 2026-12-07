from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_group_definition import ContainerGroupDefinition, ContainerGroupDefinitionDict


class CreateContainerGroupDefinitionOutput(SdkBaseModel):
    container_group_definition: Optional[ContainerGroupDefinition] = Field(
        default=UNSET, alias="ContainerGroupDefinition"
    )


class CreateContainerGroupDefinitionOutputDict(TypedDict):
    container_group_definition: NotRequired[ContainerGroupDefinitionDict]
