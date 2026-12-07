from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_access import InstanceAccess, InstanceAccessDict


class GetInstanceAccessOutput(SdkBaseModel):
    instance_access: Optional[InstanceAccess] = Field(default=UNSET, alias="InstanceAccess")


class GetInstanceAccessOutputDict(TypedDict):
    instance_access: NotRequired[InstanceAccessDict]
