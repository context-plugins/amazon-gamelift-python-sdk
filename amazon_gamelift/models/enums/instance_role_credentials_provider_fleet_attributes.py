from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceRoleCredentialsProviderFleetAttributes(str, Enum):
    """Indicates that fleet instances maintain a shared credentials file for the IAM role defined in InstanceRoleArn.
    Shared credentials allow applications that are deployed with the game server executable to communicate with other
    Amazon Web Services resources. This property is used only when the game server is integrated with the server SDK
    version 5.x. For more information about using shared credentials, see Communicate with other Amazon Web Services
    resources from your fleets. This attribute is used with fleets where ComputeType is EC2."""

    SHARED_CREDENTIAL_FILE = "SHARED_CREDENTIAL_FILE"

    __str__ = str.__str__


InstanceRoleCredentialsProviderFleetAttributesOrStr: TypeAlias = Annotated[
    InstanceRoleCredentialsProviderFleetAttributes | str,
    open_enum_validator(InstanceRoleCredentialsProviderFleetAttributes),
]
