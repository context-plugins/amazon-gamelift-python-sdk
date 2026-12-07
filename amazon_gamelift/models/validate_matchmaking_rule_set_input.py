from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidateMatchmakingRuleSetInput(SdkBaseModel):
    rule_set_body: str = Field(alias="RuleSetBody")
    """A collection of matchmaking rules to validate, formatted as a JSON string."""


class ValidateMatchmakingRuleSetInputDict(TypedDict):
    rule_set_body: str
