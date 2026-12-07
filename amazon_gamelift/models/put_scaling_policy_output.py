from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutScalingPolicyOutput(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with a fleet's scaling policy. Policy names do not need to be unique."""


class PutScalingPolicyOutputDict(TypedDict):
    name: NotRequired[str]
