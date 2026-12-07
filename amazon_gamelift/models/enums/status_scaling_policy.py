from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusScalingPolicy(str, Enum):
    """Current status of the scaling policy. The scaling policy can be in force only when in an ACTIVE status. Scaling
    policies can be suspended for individual fleets. If the policy is suspended for a fleet, the policy status does not
    change. ACTIVE -- The scaling policy can be used for auto-scaling a fleet. UPDATE_REQUESTED -- A request to update
    the scaling policy has been received. UPDATING -- A change is being made to the scaling policy. DELETE_REQUESTED --
    A request to delete the scaling policy has been received. DELETING -- The scaling policy is being deleted. DELETED
    -- The scaling policy has"""

    ACTIVE = "ACTIVE"
    UPDATE_REQUESTED = "UPDATE_REQUESTED"
    UPDATING = "UPDATING"
    DELETE_REQUESTED = "DELETE_REQUESTED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusScalingPolicyOrStr: TypeAlias = Annotated[StatusScalingPolicy | str, open_enum_validator(StatusScalingPolicy)]
