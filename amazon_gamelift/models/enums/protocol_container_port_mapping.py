from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolContainerPortMapping(str, Enum):
    """The network protocol for the port mapping. Valid values are TCP or UDP."""

    TCP = "TCP"
    UDP = "UDP"

    __str__ = str.__str__


ProtocolContainerPortMappingOrStr: TypeAlias = Annotated[
    ProtocolContainerPortMapping | str, open_enum_validator(ProtocolContainerPortMapping)
]
