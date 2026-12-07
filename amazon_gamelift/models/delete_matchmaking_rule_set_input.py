from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteMatchmakingRuleSetInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A unique identifier for the matchmaking rule set to be deleted. (Note: The rule set name is different from the
    optional "name" field in the rule set body.) You can use either the rule set name or ARN value."""


class DeleteMatchmakingRuleSetInputDict(TypedDict):
    name: str
