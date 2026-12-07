from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidateMatchmakingRuleSetOutput(SdkBaseModel):
    valid: Optional[bool] = Field(default=UNSET, alias="Valid")
    """A response indicating whether the rule set is valid."""


class ValidateMatchmakingRuleSetOutputDict(TypedDict):
    valid: NotRequired[bool]
