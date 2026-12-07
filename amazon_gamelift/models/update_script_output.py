from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .script import Script, ScriptDict


class UpdateScriptOutput(SdkBaseModel):
    script: Optional[Script] = Field(default=UNSET, alias="Script")


class UpdateScriptOutputDict(TypedDict):
    script: NotRequired[ScriptDict]
