from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonGameLiftApplicationsApi(str, Enum):
    """The operating system and other drivers. For Proton, this also includes the Proton compatibility layer."""

    PROTON = "PROTON"
    WINDOWS = "WINDOWS"
    UBUNTU = "UBUNTU"

    __str__ = str.__str__


TypeAmazonGameLiftApplicationsApiOrStr: TypeAlias = Annotated[
    TypeAmazonGameLiftApplicationsApi | str, open_enum_validator(TypeAmazonGameLiftApplicationsApi)
]
