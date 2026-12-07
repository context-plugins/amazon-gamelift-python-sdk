from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListContainerGroupDefinitionVersionsInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The unique identifier for the container group definition to retrieve properties for. You can use either the Name
    or ARN value."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListContainerGroupDefinitionVersionsInputDict(TypedDict):
    name: str
    limit: NotRequired[int]
    next_token: NotRequired[str]
