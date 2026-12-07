from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .game_session_placement import GameSessionPlacement, GameSessionPlacementDict


class DescribeGameSessionPlacementOutput(SdkBaseModel):
    game_session_placement: Optional[GameSessionPlacement] = Field(default=UNSET, alias="GameSessionPlacement")


class DescribeGameSessionPlacementOutputDict(TypedDict):
    game_session_placement: NotRequired[GameSessionPlacementDict]
