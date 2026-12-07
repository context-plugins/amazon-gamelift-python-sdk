from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compute_status_list_compute_input import ComputeStatusListComputeInputOrStr


class ListComputeInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to retrieve compute resources for."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The name of a location to retrieve compute resources for. For an Amazon GameLift Servers Anywhere fleet, use a
    custom location. For a managed fleet, provide a Amazon Web Services Region or Local Zone code (for example:
    us-west-2 or us-west-2-lax-1)."""

    container_group_definition_name: Optional[str] = Field(default=UNSET, alias="ContainerGroupDefinitionName")
    """For computes in a managed container fleet, the name of the deployed container group definition."""

    compute_status: Optional[ComputeStatusListComputeInputOrStr] = Field(default=UNSET, alias="ComputeStatus")
    """The status of computes in a managed container fleet, based on the success of the latest update deployment. ACTIVE
    -- The compute is deployed with the correct container definitions. It is ready to process game servers and host game
    sessions. IMPAIRED -- An update deployment to the compute failed, and the compute is deployed with incorrect
    container definitions."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return. Use this parameter with NextToken to get results as a set of sequential
    pages."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that indicates the start of the next sequential page of results. Use the token that is returned with a
    previous call to this operation. To start at the beginning of the result set, do not specify a value."""


class ListComputeInputDict(TypedDict):
    fleet_id: str
    location: NotRequired[str]
    container_group_definition_name: NotRequired[str]
    compute_status: NotRequired[ComputeStatusListComputeInputOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
