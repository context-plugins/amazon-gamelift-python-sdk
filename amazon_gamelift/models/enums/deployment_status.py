from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentStatus(str, Enum):
    """The status of the fleet deployment. For per-location status, see LocationalDeployment. PENDING -- Amazon GameLift
    Servers has accepted the deployment and hasn't started it yet. IN_PROGRESS -- The deployment is in progress. This
    status covers validation as well as the replacement of the fleet's containers. IMPAIRED -- The deployment failed
    validation, and the fleet kept the containers that failed validation so that you can inspect them. A deployment
    reaches this status when its impairment strategy is MAINTAIN. COMPLETE -- The deployment has completed successfully
    in every fleet location. ROLLBA"""

    IN_PROGRESS = "IN_PROGRESS"
    IMPAIRED = "IMPAIRED"
    COMPLETE = "COMPLETE"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_COMPLETE = "ROLLBACK_COMPLETE"
    CANCELLED = "CANCELLED"
    PENDING = "PENDING"

    __str__ = str.__str__


DeploymentStatusOrStr: TypeAlias = Annotated[DeploymentStatus | str, open_enum_validator(DeploymentStatus)]
