from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .container_group_definition import ContainerGroupDefinition, ContainerGroupDefinitionDict


class ListContainerGroupDefinitionsOutput(SdkBaseModel):
    container_group_definitions: Optional[list[ContainerGroupDefinition]] = Field(
        default=UNSET, alias="ContainerGroupDefinitions"
    )
    """A result set of container group definitions that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListContainerGroupDefinitionsOutputDict(TypedDict):
    container_group_definitions: NotRequired[list[ContainerGroupDefinitionDict]]
    next_token: NotRequired[str]
