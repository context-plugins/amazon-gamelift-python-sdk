from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeFleetDeploymentInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the container fleet. You can use either the fleet ID or ARN value."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="DeploymentId")
    """A unique identifier for the deployment to return information for."""


class DescribeFleetDeploymentInputDict(TypedDict):
    fleet_id: str
    deployment_id: NotRequired[str]
