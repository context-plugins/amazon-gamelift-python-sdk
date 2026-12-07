from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deployment_status_locational_deployment import DeploymentStatusLocationalDeploymentOrStr


class LocationalDeployment(SdkBaseModel):
    deployment_status: Optional[DeploymentStatusLocationalDeploymentOrStr] = Field(
        default=UNSET, alias="DeploymentStatus"
    )
    """The status of fleet deployment activity in the location. IN_PROGRESS -- The deployment is in progress in the
    location. This status covers validation as well as the replacement of the location's containers. IMPAIRED -- The
    deployment failed validation in the location, and the location kept the containers that failed validation so that
    you can inspect them. A location reaches this status when the deployment's impairment strategy is MAINTAIN. COMPLETE
    -- The deployment has completed successfully in the location. ROLLBACK_IN_PROGRESS -- The deployment failed and
    rollback has been initiated in the"""


class LocationalDeploymentDict(TypedDict):
    deployment_status: NotRequired[DeploymentStatusLocationalDeploymentOrStr]
