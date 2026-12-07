from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GameliftstreamsListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A collection of tags that have been assigned to the specified resource."""


class GameliftstreamsListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
