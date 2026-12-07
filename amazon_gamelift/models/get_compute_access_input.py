from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetComputeAccessInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet that holds the compute resource that you want to connect to. You can use either
    the fleet ID or ARN value."""

    compute_name: str = Field(alias="ComputeName")
    """A unique identifier for the compute resource that you want to connect to. For an EC2 fleet, use an instance ID.
    For a managed container fleet, use a compute name. You can retrieve a fleet's compute names by calling
    ListCompute."""


class GetComputeAccessInputDict(TypedDict):
    fleet_id: str
    compute_name: str
