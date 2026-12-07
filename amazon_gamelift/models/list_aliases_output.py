from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alias import Alias, AliasDict


class ListAliasesOutput(SdkBaseModel):
    aliases: Optional[list[Alias]] = Field(default=UNSET, alias="Aliases")
    """A collection of alias resources that match the request parameters."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListAliasesOutputDict(TypedDict):
    aliases: NotRequired[list[AliasDict]]
    next_token: NotRequired[str]
