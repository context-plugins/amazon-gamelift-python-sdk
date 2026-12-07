from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonGameLiftContainerGroupDefinitionApi(str, Enum):
    """The network protocol that these ports support."""

    TCP = "TCP"
    UDP = "UDP"

    __str__ = str.__str__


ProtocolAmazonGameLiftContainerGroupDefinitionApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonGameLiftContainerGroupDefinitionApi | str,
    open_enum_validator(ProtocolAmazonGameLiftContainerGroupDefinitionApi),
]
