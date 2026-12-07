from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInstanceAccessInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet that contains the instance you want to access. You can request access to
    instances in EC2 fleets with the following statuses: ACTIVATING, ACTIVE, or ERROR. Use either a fleet ID or an ARN
    value. You can access fleets in ERROR status for a short period of time before Amazon GameLift Servers deletes
    them."""

    instance_id: str = Field(alias="InstanceId")
    """A unique identifier for the instance you want to access. You can access an instance in any status."""


class GetInstanceAccessInputDict(TypedDict):
    fleet_id: str
    instance_id: str
