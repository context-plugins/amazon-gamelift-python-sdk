from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .script import Script, ScriptDict


class ListScriptsOutput(SdkBaseModel):
    scripts: Optional[list[Script]] = Field(default=UNSET, alias="Scripts")
    """A set of properties describing the requested script."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListScriptsOutputDict(TypedDict):
    scripts: NotRequired[list[ScriptDict]]
    next_token: NotRequired[str]
