from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    """The key for a developer-defined key value pair for tagging an Amazon Web Services resource."""

    value: str = Field(alias="Value")
    """The value for a developer-defined key value pair for tagging an Amazon Web Services resource."""


class TagModelDict(TypedDict):
    key: str
    value: str
