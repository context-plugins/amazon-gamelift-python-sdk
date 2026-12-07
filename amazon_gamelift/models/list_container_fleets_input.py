from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListContainerFleetsInput(SdkBaseModel):
    container_group_definition_name: Optional[str] = Field(default=UNSET, alias="ContainerGroupDefinitionName")
    """The container group definition to filter the list on. Use this parameter to retrieve only those fleets that use
    the specified container group definition. You can specify the container group definition's name to get fleets with
    the latest versions. Alternatively, provide an ARN value to get fleets with a specific version number."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListContainerFleetsInputDict(TypedDict):
    container_group_definition_name: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
