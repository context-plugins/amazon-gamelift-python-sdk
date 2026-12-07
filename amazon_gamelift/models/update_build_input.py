from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateBuildInput(SdkBaseModel):
    build_id: str = Field(alias="BuildId")
    """A unique identifier for the build to update. You can use either the build ID or ARN value."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a build. Build names do not need to be unique."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """Version information that is associated with a build or script. Version strings do not need to be unique."""


class UpdateBuildInputDict(TypedDict):
    build_id: str
    name: NotRequired[str]
    version: NotRequired[str]
