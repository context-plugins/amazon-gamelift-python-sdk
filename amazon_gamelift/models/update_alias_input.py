from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .routing_strategy import RoutingStrategy, RoutingStrategyDict


class UpdateAliasInput(SdkBaseModel):
    alias_id: str = Field(alias="AliasId")
    """A unique identifier for the alias that you want to update. You can use either the alias ID or ARN value."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with an alias. Alias names do not need to be unique."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable description of the alias."""

    routing_strategy: Optional[RoutingStrategy] = Field(default=UNSET, alias="RoutingStrategy")


class UpdateAliasInputDict(TypedDict):
    alias_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    routing_strategy: NotRequired[RoutingStrategyDict]
