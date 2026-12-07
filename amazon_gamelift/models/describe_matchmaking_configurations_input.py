from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeMatchmakingConfigurationsInput(SdkBaseModel):
    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """A unique identifier for the matchmaking configuration(s) to retrieve. You can use either the configuration name
    or ARN value. To request all existing configurations, leave this parameter empty."""

    rule_set_name: Optional[str] = Field(default=UNSET, alias="RuleSetName")
    """A unique identifier for the matchmaking rule set. You can use either the rule set name or ARN value. Use this
    parameter to retrieve all matchmaking configurations that use this rule set."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages. This parameter is limited to 10."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class DescribeMatchmakingConfigurationsInputDict(TypedDict):
    names: NotRequired[list[str]]
    rule_set_name: NotRequired[str]
    limit: NotRequired[int]
    next_token: NotRequired[str]
