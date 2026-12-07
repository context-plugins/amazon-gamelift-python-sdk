from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alias import Alias, AliasDict


class DescribeAliasOutput(SdkBaseModel):
    alias: Optional[Alias] = Field(default=UNSET, alias="Alias")


class DescribeAliasOutputDict(TypedDict):
    alias: NotRequired[AliasDict]
