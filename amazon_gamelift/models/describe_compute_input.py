from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeComputeInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet that the compute belongs to. You can use either the fleet ID or ARN value."""

    compute_name: str = Field(alias="ComputeName")
    """The unique identifier of the compute resource to retrieve properties for. For a managed container fleet or
    Anywhere fleet, use a compute name. For an EC2 fleet, use an instance ID. To retrieve a fleet's compute identifiers,
    call ListCompute."""


class DescribeComputeInputDict(TypedDict):
    fleet_id: str
    compute_name: str
