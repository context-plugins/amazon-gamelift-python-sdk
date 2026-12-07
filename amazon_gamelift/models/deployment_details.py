from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeploymentDetails(SdkBaseModel):
    latest_deployment_id: Optional[str] = Field(default=UNSET, alias="LatestDeploymentId")
    """A unique identifier for a fleet deployment."""


class DeploymentDetailsDict(TypedDict):
    latest_deployment_id: NotRequired[str]
