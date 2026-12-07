from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatingSystemCreateBuildInput(str, Enum):
    """The operating system that your game server binaries run on. This value determines the type of fleet resources
    that you use for this build. If your game build contains multiple executables, they all must run on the same
    operating system. You must specify a valid operating system in this request. There is no default value. You can't
    change a build's operating system later. Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more
    details in the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use server SDK version 4.x for
    Amazon GameLift Servers, first update the gam"""

    WINDOWS_2012 = "WINDOWS_2012"
    AMAZON_LINUX = "AMAZON_LINUX"
    AMAZON_LINUX_2 = "AMAZON_LINUX_2"
    WINDOWS_2016 = "WINDOWS_2016"
    AMAZON_LINUX_2023 = "AMAZON_LINUX_2023"
    WINDOWS_2022 = "WINDOWS_2022"

    __str__ = str.__str__


OperatingSystemCreateBuildInputOrStr: TypeAlias = Annotated[
    OperatingSystemCreateBuildInput | str, open_enum_validator(OperatingSystemCreateBuildInput)
]
