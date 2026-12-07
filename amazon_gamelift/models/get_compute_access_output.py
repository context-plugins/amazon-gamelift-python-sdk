from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_credentials import AwsCredentials, AwsCredentialsDict
from .container_identifier import ContainerIdentifier, ContainerIdentifierDict


class GetComputeAccessOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """The ID of the fleet that holds the compute resource to be accessed."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    compute_name: Optional[str] = Field(default=UNSET, alias="ComputeName")
    """The identifier of the compute resource to be accessed. This value might be either a compute name or an instance
    ID."""

    compute_arn: Optional[str] = Field(default=UNSET, alias="ComputeArn")
    """The Amazon Resource Name (ARN) that is assigned to an Amazon GameLift Servers compute resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::compute/compute-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    credentials: Optional[AwsCredentials] = Field(default=UNSET, alias="Credentials")
    target: Optional[str] = Field(default=UNSET, alias="Target")
    """The instance ID where the compute resource is running."""

    container_identifiers: Optional[list[ContainerIdentifier]] = Field(default=UNSET, alias="ContainerIdentifiers")
    """For a managed container fleet, a list of containers on the compute. Use the container runtime ID with Docker
    commands to connect to a specific container."""


class GetComputeAccessOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    compute_name: NotRequired[str]
    compute_arn: NotRequired[str]
    credentials: NotRequired[AwsCredentialsDict]
    target: NotRequired[str]
    container_identifiers: NotRequired[list[ContainerIdentifierDict]]
