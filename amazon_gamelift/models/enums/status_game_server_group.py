from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGameServerGroup(str, Enum):
    """The current status of the game server group. Possible statuses include: NEW - Amazon GameLift Servers FleetIQ has
    validated the CreateGameServerGroup() request. ACTIVATING - Amazon GameLift Servers FleetIQ is setting up a game
    server group, which includes creating an Auto Scaling group in your Amazon Web Services account. ACTIVE - The game
    server group has been successfully created. DELETE_SCHEDULED - A request to delete the game server group has been
    received. DELETING - Amazon GameLift Servers FleetIQ has received a valid DeleteGameServerGroup() request and is
    processing it. Amazon GameLift"""

    NEW = "NEW"
    ACTIVATING = "ACTIVATING"
    ACTIVE = "ACTIVE"
    DELETE_SCHEDULED = "DELETE_SCHEDULED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusGameServerGroupOrStr: TypeAlias = Annotated[
    StatusGameServerGroup | str, open_enum_validator(StatusGameServerGroup)
]
