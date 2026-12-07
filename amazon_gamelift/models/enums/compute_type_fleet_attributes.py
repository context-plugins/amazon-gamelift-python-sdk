from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputeTypeFleetAttributes(str, Enum):
    """The type of compute resource used to host your game servers. You can use your own compute resources with Amazon
    GameLift Servers Anywhere or use Amazon EC2 instances with managed Amazon GameLift Servers."""

    EC2 = "EC2"
    ANYWHERE = "ANYWHERE"

    __str__ = str.__str__


ComputeTypeFleetAttributesOrStr: TypeAlias = Annotated[
    ComputeTypeFleetAttributes | str, open_enum_validator(ComputeTypeFleetAttributes)
]
