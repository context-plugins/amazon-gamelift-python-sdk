from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_deployment import FleetDeployment, FleetDeploymentDict
from .locational_deployment import LocationalDeployment, LocationalDeploymentDict


class DescribeFleetDeploymentOutput(SdkBaseModel):
    fleet_deployment: Optional[FleetDeployment] = Field(default=UNSET, alias="FleetDeployment")
    locational_deployments: Optional[dict[str, LocationalDeployment]] = Field(
        default=UNSET, alias="LocationalDeployments"
    )
    """If the deployment is for a multi-location fleet, the requests returns the deployment status in each fleet
    location."""


class DescribeFleetDeploymentOutputDict(TypedDict):
    fleet_deployment: NotRequired[FleetDeploymentDict]
    locational_deployments: NotRequired[dict[str, LocationalDeploymentDict]]
