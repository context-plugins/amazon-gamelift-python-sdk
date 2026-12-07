from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute import Compute, ComputeDict


class RegisterComputeOutput(SdkBaseModel):
    compute: Optional[Compute] = Field(default=UNSET, alias="Compute")


class RegisterComputeOutputDict(TypedDict):
    compute: NotRequired[ComputeDict]
