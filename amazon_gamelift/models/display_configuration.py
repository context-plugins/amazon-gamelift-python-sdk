from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resolution import Resolution, ResolutionDict


class DisplayConfiguration(SdkBaseModel):
    resolution: Optional[Resolution] = Field(default=UNSET, alias="Resolution")


class DisplayConfigurationDict(TypedDict):
    resolution: NotRequired[ResolutionDict]
