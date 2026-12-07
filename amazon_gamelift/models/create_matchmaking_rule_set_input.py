from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateMatchmakingRuleSetInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A unique identifier for the matchmaking rule set. A matchmaking configuration identifies the rule set it uses by
    this name value. Note that the rule set name is different from the optional name field in the rule set body."""

    rule_set_body: str = Field(alias="RuleSetBody")
    """A collection of matchmaking rules, formatted as a JSON string. Comments are not allowed in JSON, but most
    elements support a description field."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new matchmaking rule set resource. Tags are developer-defined key-value pairs.
    Tagging Amazon Web Services resources is useful for resource management, access management and cost allocation. For
    more information, see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference."""


class CreateMatchmakingRuleSetInputDict(TypedDict):
    name: str
    rule_set_body: str
    tags: NotRequired[list[TagModelDict]]
