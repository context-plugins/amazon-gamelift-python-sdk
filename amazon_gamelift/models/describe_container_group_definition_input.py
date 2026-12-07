from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeContainerGroupDefinitionInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The unique identifier for the container group definition to retrieve properties for. You can use either the Name
    or ARN value."""

    version_number: Optional[int] = Field(default=UNSET, alias="VersionNumber")
    """The specific version to retrieve."""


class DescribeContainerGroupDefinitionInputDict(TypedDict):
    name: str
    version_number: NotRequired[int]
