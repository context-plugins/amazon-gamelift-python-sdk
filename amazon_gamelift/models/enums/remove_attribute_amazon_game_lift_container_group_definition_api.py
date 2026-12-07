from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemoveAttributeAmazonGameLiftContainerGroupDefinitionApi(str, Enum):
    TOTAL_VCPU_LIMIT = "TOTAL_VCPU_LIMIT"

    __str__ = str.__str__


RemoveAttributeAmazonGameLiftContainerGroupDefinitionApiOrStr: TypeAlias = Annotated[
    RemoveAttributeAmazonGameLiftContainerGroupDefinitionApi | str,
    open_enum_validator(RemoveAttributeAmazonGameLiftContainerGroupDefinitionApi),
]
