from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeScriptInput(SdkBaseModel):
    script_id: str = Field(alias="ScriptId")
    """A unique identifier for the Realtime script to retrieve properties for. You can use either the script ID or ARN
    value."""


class DescribeScriptInputDict(TypedDict):
    script_id: str
