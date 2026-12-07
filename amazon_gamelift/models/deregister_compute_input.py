from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterComputeInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet the compute resource is currently registered to."""

    compute_name: str = Field(alias="ComputeName")
    """The unique identifier of the compute resource to deregister. For an Anywhere fleet compute, use the registered
    compute name."""


class DeregisterComputeInputDict(TypedDict):
    fleet_id: str
    compute_name: str
