from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatingSystemInstanceAccess(str, Enum):
    """Operating system that is running on the instance."""

    WINDOWS_2012 = "WINDOWS_2012"
    AMAZON_LINUX = "AMAZON_LINUX"
    AMAZON_LINUX_2 = "AMAZON_LINUX_2"
    WINDOWS_2016 = "WINDOWS_2016"
    AMAZON_LINUX_2023 = "AMAZON_LINUX_2023"
    WINDOWS_2022 = "WINDOWS_2022"

    __str__ = str.__str__


OperatingSystemInstanceAccessOrStr: TypeAlias = Annotated[
    OperatingSystemInstanceAccess | str, open_enum_validator(OperatingSystemInstanceAccess)
]
