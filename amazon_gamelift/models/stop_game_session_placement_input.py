from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopGameSessionPlacementInput(SdkBaseModel):
    placement_id: str = Field(alias="PlacementId")
    """A unique identifier for a game session placement to stop."""


class StopGameSessionPlacementInputDict(TypedDict):
    placement_id: str
