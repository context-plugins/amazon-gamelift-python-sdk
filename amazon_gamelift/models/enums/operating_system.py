from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatingSystem(str, Enum):
    """Operating system that the game server binaries are built to run on. This value determines the type of fleet
    resources that you can use for this build. Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more
    details in the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use server SDK version 4.x for
    Amazon GameLift Servers, first update the game server build to server SDK 5.x, and then deploy to AL2023 instances.
    See Migrate to server SDK version 5."""

    WINDOWS_2012 = "WINDOWS_2012"
    AMAZON_LINUX = "AMAZON_LINUX"
    AMAZON_LINUX_2 = "AMAZON_LINUX_2"
    WINDOWS_2016 = "WINDOWS_2016"
    AMAZON_LINUX_2023 = "AMAZON_LINUX_2023"
    WINDOWS_2022 = "WINDOWS_2022"

    __str__ = str.__str__


OperatingSystemOrStr: TypeAlias = Annotated[OperatingSystem | str, open_enum_validator(OperatingSystem)]
