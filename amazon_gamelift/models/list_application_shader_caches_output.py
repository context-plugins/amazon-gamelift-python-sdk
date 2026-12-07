from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .shader_cache_summary import ShaderCacheSummary, ShaderCacheSummaryDict


class ListApplicationShaderCachesOutput(SdkBaseModel):
    items: Optional[list[ShaderCacheSummary]] = Field(default=UNSET, alias="Items")
    """A collection of shader cache metadata for the specified Amazon GameLift Streams application. Each item includes
    the shader cache status, associated stream groups, and storage size."""


class ListApplicationShaderCachesOutputDict(TypedDict):
    items: NotRequired[list[ShaderCacheSummaryDict]]
