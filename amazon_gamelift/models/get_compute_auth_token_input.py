from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetComputeAuthTokenInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet that the compute is registered to."""

    compute_name: str = Field(alias="ComputeName")
    """The name of the compute resource you are requesting the authentication token for. For an Anywhere fleet compute,
    use the registered compute name. For an EC2 fleet instance, use the instance ID."""


class GetComputeAuthTokenInputDict(TypedDict):
    fleet_id: str
    compute_name: str
