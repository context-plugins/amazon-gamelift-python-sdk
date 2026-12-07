from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLocationInput(SdkBaseModel):
    location_name: str = Field(alias="LocationName")
    """The location name of the custom location to be deleted."""


class DeleteLocationInputDict(TypedDict):
    location_name: str
