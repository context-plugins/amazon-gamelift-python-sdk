from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentStatusLocationalDeployment(str, Enum):
    """The status of fleet deployment activity in the location. IN_PROGRESS -- The deployment is in progress in the
    location. This status covers validation as well as the replacement of the location's containers. IMPAIRED -- The
    deployment failed validation in the location, and the location kept the containers that failed validation so that
    you can inspect them. A location reaches this status when the deployment's impairment strategy is MAINTAIN. COMPLETE
    -- The deployment has completed successfully in the location. ROLLBACK_IN_PROGRESS -- The deployment failed and
    rollback has been initiated in the"""

    IN_PROGRESS = "IN_PROGRESS"
    IMPAIRED = "IMPAIRED"
    COMPLETE = "COMPLETE"
    ROLLBACK_IN_PROGRESS = "ROLLBACK_IN_PROGRESS"
    ROLLBACK_COMPLETE = "ROLLBACK_COMPLETE"
    CANCELLED = "CANCELLED"
    PENDING = "PENDING"

    __str__ = str.__str__


DeploymentStatusLocationalDeploymentOrStr: TypeAlias = Annotated[
    DeploymentStatusLocationalDeployment | str, open_enum_validator(DeploymentStatusLocationalDeployment)
]
