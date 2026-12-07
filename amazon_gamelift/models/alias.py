from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .routing_strategy import RoutingStrategy, RoutingStrategyDict


class Alias(SdkBaseModel):
    alias_id: Optional[str] = Field(default=UNSET, alias="AliasId")
    """A unique identifier for the alias. Alias IDs are unique within a Region."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A descriptive label that is associated with an alias. Alias names do not need to be unique."""

    alias_arn: Optional[str] = Field(default=UNSET, alias="AliasArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers alias resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::alias/alias-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912. In a GameLift alias ARN, the resource ID
    matches the alias ID value."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A human-readable description of an alias."""

    routing_strategy: Optional[RoutingStrategy] = Field(default=UNSET, alias="RoutingStrategy")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The time that this data object was last modified. Format is a number expressed in Unix time as milliseconds (for
    example "1469498468.057")."""


class AliasDict(TypedDict):
    alias_id: NotRequired[str]
    name: NotRequired[str]
    alias_arn: NotRequired[str]
    description: NotRequired[str]
    routing_strategy: NotRequired[RoutingStrategyDict]
    creation_time: NotRequired[RFC3339DateTime]
    last_updated_time: NotRequired[RFC3339DateTime]
