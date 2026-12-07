from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .location_model import LocationModel, LocationModelDict


class CreateLocationOutput(SdkBaseModel):
    location: Optional[LocationModel] = Field(default=UNSET, alias="Location")


class CreateLocationOutputDict(TypedDict):
    location: NotRequired[LocationModelDict]
