from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteScriptInput(SdkBaseModel):
    script_id: str = Field(alias="ScriptId")
    """A unique identifier for the Realtime script to delete. You can use either the script ID or ARN value."""


class DeleteScriptInputDict(TypedDict):
    script_id: str
