from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_strategy import RoutingStrategy, RoutingStrategyDict
from .tag_model import TagModel, TagModelDict


class CreateAliasInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """A descriptive label that is associated with an alias. Alias names do not need to be unique."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable description of the alias."""

    routing_strategy: RoutingStrategy = Field(alias="RoutingStrategy")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of labels to assign to the new alias resource. Tags are developer-defined key-value pairs. Tagging Amazon
    Web Services resources is useful for resource management, access management and cost allocation. For more
    information, see Tagging Amazon Web Services Resources in the Amazon Web Services General Reference."""


class CreateAliasInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    routing_strategy: RoutingStrategyDict
    tags: NotRequired[list[TagModelDict]]
