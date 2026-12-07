from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_deployment import FleetDeployment, FleetDeploymentDict


class ListFleetDeploymentsOutput(SdkBaseModel):
    fleet_deployments: Optional[list[FleetDeployment]] = Field(default=UNSET, alias="FleetDeployments")
    """The requested deployment information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates where to resume retrieving results on the next call to this operation. If no token is
    returned, these results represent the end of the list."""


class ListFleetDeploymentsOutputDict(TypedDict):
    fleet_deployments: NotRequired[list[FleetDeploymentDict]]
    next_token: NotRequired[str]
