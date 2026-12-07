from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeBuildInput(SdkBaseModel):
    build_id: str = Field(alias="BuildId")
    """A unique identifier for the build to retrieve properties for. You can use either the build ID or ARN value."""


class DescribeBuildInputDict(TypedDict):
    build_id: str
