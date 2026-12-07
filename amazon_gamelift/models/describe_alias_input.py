from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeAliasInput(SdkBaseModel):
    alias_id: str = Field(alias="AliasId")
    """The unique identifier for the fleet alias that you want to retrieve. You can use either the alias ID or ARN
    value."""


class DescribeAliasInputDict(TypedDict):
    alias_id: str
