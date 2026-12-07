from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputeType(str, Enum):
    """The type of compute resource used to host your game servers. EC2 – The game server build is deployed to Amazon
    EC2 instances for cloud hosting. This is the default setting. ANYWHERE – Game servers and supporting software are
    deployed to compute resources that you provide and manage. With this compute type, you can also set the
    AnywhereConfiguration parameter."""

    EC2 = "EC2"
    ANYWHERE = "ANYWHERE"

    __str__ = str.__str__


ComputeTypeOrStr: TypeAlias = Annotated[ComputeType | str, open_enum_validator(ComputeType)]
