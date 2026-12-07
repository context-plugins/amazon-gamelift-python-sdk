from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PerformanceStatsConfiguration(SdkBaseModel):
    shared_with_client: Optional[bool] = Field(default=UNSET, alias="SharedWithClient")
    """Performance stats for the session are streamed to the client when set to true. Defaults to false."""


class PerformanceStatsConfigurationDict(TypedDict):
    shared_with_client: NotRequired[bool]
