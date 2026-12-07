from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteMatchmakingConfigurationInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A unique identifier for the matchmaking configuration. You can use either the configuration name or ARN value."""


class DeleteMatchmakingConfigurationInputDict(TypedDict):
    name: str
