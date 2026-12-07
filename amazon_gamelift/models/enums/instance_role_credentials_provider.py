from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceRoleCredentialsProvider(str, Enum):
    """Prompts Amazon GameLift Servers to generate a shared credentials file for the IAM role that's defined in
    InstanceRoleArn. The shared credentials file is stored on each fleet instance and refreshed as needed. Use shared
    credentials for applications that are deployed along with the game server executable, if the game server is
    integrated with server SDK version 5.x. For more information about using shared credentials, see Communicate with
    other Amazon Web Services resources from your fleets."""

    SHARED_CREDENTIAL_FILE = "SHARED_CREDENTIAL_FILE"

    __str__ = str.__str__


InstanceRoleCredentialsProviderOrStr: TypeAlias = Annotated[
    InstanceRoleCredentialsProvider | str, open_enum_validator(InstanceRoleCredentialsProvider)
]
