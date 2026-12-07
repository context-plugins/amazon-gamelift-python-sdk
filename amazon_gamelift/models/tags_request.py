from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str] = Field(alias="Tags")
    """A list of tags, in the form of key-value pairs, to assign to the specified Amazon GameLift Streams resource."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
