from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_level import AccessLevelOrStr


class ContainerMountPoint(SdkBaseModel):
    instance_path: str = Field(alias="InstancePath")
    """The path to the source file or directory."""

    container_path: Optional[str] = Field(default=UNSET, alias="ContainerPath")
    """The mount path on the container. If this property isn't set, the instance path is used."""

    access_level: Optional[AccessLevelOrStr] = Field(default=UNSET, alias="AccessLevel")
    """The type of access for the container."""


class ContainerMountPointDict(TypedDict):
    instance_path: str
    container_path: NotRequired[str]
    access_level: NotRequired[AccessLevelOrStr]
