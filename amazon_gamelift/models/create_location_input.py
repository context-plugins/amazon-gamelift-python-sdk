from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateLocationInput(SdkBaseModel):
    location_name: str = Field(alias="LocationName")
    """A descriptive name for the custom location."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new resource. Tags are developer-defined key-value pairs. Tagging Amazon Web
    Services resources is useful for resource management, access management, and cost allocation. For more information,
    see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference."""


class CreateLocationInputDict(TypedDict):
    location_name: str
    tags: NotRequired[list[TagModelDict]]
