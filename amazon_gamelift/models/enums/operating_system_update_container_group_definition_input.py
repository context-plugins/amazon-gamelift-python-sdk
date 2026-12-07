from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatingSystemUpdateContainerGroupDefinitionInput(str, Enum):
    """The platform that all containers in the group use. Containers in a group must run on the same operating system.
    Amazon Linux 2 (AL2) will reach end of support on 6/30/2026. See more details in the Amazon Linux 2 FAQs. For game
    servers that are hosted on AL2 and use server SDK version 4.x for Amazon GameLift Servers, first update the game
    server build to server SDK 5.x, and then deploy to AL2023 instances. See Migrate to server SDK version 5."""

    AMAZON_LINUX_2023 = "AMAZON_LINUX_2023"

    __str__ = str.__str__


OperatingSystemUpdateContainerGroupDefinitionInputOrStr: TypeAlias = Annotated[
    OperatingSystemUpdateContainerGroupDefinitionInput | str,
    open_enum_validator(OperatingSystemUpdateContainerGroupDefinitionInput),
]
