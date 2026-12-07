from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteContainerGroupDefinitionInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The unique identifier for the container group definition to delete. You can use either the Name or ARN value."""

    version_number: Optional[int] = Field(default=UNSET, alias="VersionNumber")
    """The specific version to delete."""

    version_count_to_retain: Optional[int] = Field(default=UNSET, alias="VersionCountToRetain")
    """The number of most recent versions to keep while deleting all older versions."""


class DeleteContainerGroupDefinitionInputDict(TypedDict):
    name: str
    version_number: NotRequired[int]
    version_count_to_retain: NotRequired[int]
