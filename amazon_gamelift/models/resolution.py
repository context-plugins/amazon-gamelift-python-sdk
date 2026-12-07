from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Resolution(SdkBaseModel):
    width: int = Field(alias="Width")
    """The width of the stream session's virtual monitor, in pixels. The value must be an even number."""

    height: int = Field(alias="Height")
    """The height of the stream session's virtual monitor, in pixels. The value must be an even number."""


class ResolutionDict(TypedDict):
    width: int
    height: int
