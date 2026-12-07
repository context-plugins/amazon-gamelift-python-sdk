from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGameSessionPlacementInput(SdkBaseModel):
    placement_id: str = Field(alias="PlacementId")
    """A unique identifier for a game session placement to retrieve."""


class DescribeGameSessionPlacementInputDict(TypedDict):
    placement_id: str
