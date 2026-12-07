from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matchmaking_configuration import MatchmakingConfiguration, MatchmakingConfigurationDict


class CreateMatchmakingConfigurationOutput(SdkBaseModel):
    configuration: Optional[MatchmakingConfiguration] = Field(default=UNSET, alias="Configuration")


class CreateMatchmakingConfigurationOutputDict(TypedDict):
    configuration: NotRequired[MatchmakingConfigurationDict]
