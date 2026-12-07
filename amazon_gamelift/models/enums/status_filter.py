from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFilter(str, Enum):
    """Scaling policy status to filter results on. A scaling policy is only in force when in an ACTIVE status. ACTIVE --
    The scaling policy is currently in force. UPDATEREQUESTED -- A request to update the scaling policy has been
    received. UPDATING -- A change is being made to the scaling policy. DELETEREQUESTED -- A request to delete the
    scaling policy has been received. DELETING -- The scaling policy is being deleted. DELETED -- The scaling policy has
    been deleted. ERROR -- An error occurred in creating the policy. It should be removed and recreated."""

    ACTIVE = "ACTIVE"
    UPDATE_REQUESTED = "UPDATE_REQUESTED"
    UPDATING = "UPDATING"
    DELETE_REQUESTED = "DELETE_REQUESTED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusFilterOrStr: TypeAlias = Annotated[StatusFilter | str, open_enum_validator(StatusFilter)]
