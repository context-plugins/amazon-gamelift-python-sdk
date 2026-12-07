from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matchmaking_configuration import MatchmakingConfiguration, MatchmakingConfigurationDict


class DescribeMatchmakingConfigurationsOutput(SdkBaseModel):
    configurations: Optional[list[MatchmakingConfiguration]] = Field(default=UNSET, alias="Configurations")
    """A collection of requested matchmaking configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class DescribeMatchmakingConfigurationsOutputDict(TypedDict):
    configurations: NotRequired[list[MatchmakingConfigurationDict]]
    next_token: NotRequired[str]
