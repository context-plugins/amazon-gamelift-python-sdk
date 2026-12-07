from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResolveAliasInput(SdkBaseModel):
    alias_id: str = Field(alias="AliasId")
    """The unique identifier of the alias that you want to retrieve a fleet ID for. You can use either the alias ID or
    ARN value."""


class ResolveAliasInputDict(TypedDict):
    alias_id: str
