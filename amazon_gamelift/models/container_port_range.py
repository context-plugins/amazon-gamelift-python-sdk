from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.protocol_amazon_game_lift_container_group_definition_api import (
    ProtocolAmazonGameLiftContainerGroupDefinitionApiOrStr,
)


class ContainerPortRange(SdkBaseModel):
    from_port: int = Field(alias="FromPort")
    """A starting value for the range of allowed port numbers."""

    to_port: int = Field(alias="ToPort")
    """An ending value for the range of allowed port numbers. Port numbers are end-inclusive. This value must be equal
    to or greater than FromPort."""

    protocol: ProtocolAmazonGameLiftContainerGroupDefinitionApiOrStr = Field(alias="Protocol")
    """The network protocol that these ports support."""


class ContainerPortRangeDict(TypedDict):
    from_port: int
    to_port: int
    protocol: ProtocolAmazonGameLiftContainerGroupDefinitionApiOrStr
