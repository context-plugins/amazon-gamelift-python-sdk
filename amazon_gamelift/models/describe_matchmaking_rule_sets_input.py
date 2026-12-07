from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeMatchmakingRuleSetsInput(SdkBaseModel):
    names: Optional[list[str]] = Field(default=UNSET, alias="Names")
    """A list of one or more matchmaking rule set names to retrieve details for. (Note: The rule set name is different
    from the optional "name" field in the rule set body.) You can use either the rule set name or ARN value."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class DescribeMatchmakingRuleSetsInputDict(TypedDict):
    names: NotRequired[list[str]]
    limit: NotRequired[int]
    next_token: NotRequired[str]
