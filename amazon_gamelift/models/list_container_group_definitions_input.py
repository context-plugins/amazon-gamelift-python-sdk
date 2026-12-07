from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.container_group_type_list_container_group_definitions_input import (
    ContainerGroupTypeListContainerGroupDefinitionsInputOrStr,
)


class ListContainerGroupDefinitionsInput(SdkBaseModel):
    container_group_type: Optional[ContainerGroupTypeListContainerGroupDefinitionsInputOrStr] = Field(
        default=UNSET, alias="ContainerGroupType"
    )
    """The type of container group to retrieve. Container group type determines how Amazon GameLift Servers deploys the
    container group on each fleet instance."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListContainerGroupDefinitionsInputDict(TypedDict):
    container_group_type: NotRequired[ContainerGroupTypeListContainerGroupDefinitionsInputOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
