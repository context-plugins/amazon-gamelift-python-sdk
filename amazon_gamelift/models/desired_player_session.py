from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DesiredPlayerSession(SdkBaseModel):
    player_id: Optional[str] = Field(default=UNSET, alias="PlayerId")
    """A unique identifier for a player to associate with the player session."""

    player_data: Optional[str] = Field(default=UNSET, alias="PlayerData")
    """Developer-defined information related to a player. Amazon GameLift Servers does not use this data, so it can be
    formatted as needed for use in the game."""


class DesiredPlayerSessionDict(TypedDict):
    player_id: NotRequired[str]
    player_data: NotRequired[str]
