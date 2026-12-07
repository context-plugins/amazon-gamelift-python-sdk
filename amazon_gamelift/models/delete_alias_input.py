from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAliasInput(SdkBaseModel):
    alias_id: str = Field(alias="AliasId")
    """A unique identifier of the alias that you want to delete. You can use either the alias ID or ARN value."""


class DeleteAliasInputDict(TypedDict):
    alias_id: str
