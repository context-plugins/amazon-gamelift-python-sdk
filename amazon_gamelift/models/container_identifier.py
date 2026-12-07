from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContainerIdentifier(SdkBaseModel):
    container_name: Optional[str] = Field(default=UNSET, alias="ContainerName")
    """The identifier for a container that's running in a compute."""

    container_runtime_id: Optional[str] = Field(default=UNSET, alias="ContainerRuntimeId")
    """The runtime ID for the container that's running in a compute. This value is unique within the compute. It is
    returned as a ContainerAttribute value in a Compute object."""


class ContainerIdentifierDict(TypedDict):
    container_name: NotRequired[str]
    container_runtime_id: NotRequired[str]
