from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .build import Build, BuildDict


class UpdateBuildOutput(SdkBaseModel):
    build: Optional[Build] = Field(default=UNSET, alias="Build")


class UpdateBuildOutputDict(TypedDict):
    build: NotRequired[BuildDict]
