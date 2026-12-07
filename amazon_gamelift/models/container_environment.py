from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContainerEnvironment(SdkBaseModel):
    name: str = Field(alias="Name")
    """The environment variable name."""

    value: str = Field(alias="Value")
    """The environment variable value."""


class ContainerEnvironmentDict(TypedDict):
    name: str
    value: str
