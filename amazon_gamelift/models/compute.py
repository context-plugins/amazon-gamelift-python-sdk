from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .container_attribute import ContainerAttribute, ContainerAttributeDict
from .enums.compute_status import ComputeStatusOrStr
from .enums.operating_system_compute import OperatingSystemComputeOrStr
from .enums.type_compute import TypeComputeOrStr


class Compute(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that the compute belongs to."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) of the fleet that the compute belongs to."""

    compute_name: Optional[str] = Field(default=UNSET, alias="ComputeName")
    """A descriptive label for the compute resource. For instances in a managed EC2 fleet, the compute name is the same
    value as the InstanceId ID."""

    compute_arn: Optional[str] = Field(default=UNSET, alias="ComputeArn")
    """The ARN that is assigned to a compute resource and uniquely identifies it. ARNs are unique across locations.
    Instances in managed EC2 fleets are not assigned a Compute ARN."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of a compute resource. Amazon GameLift Servers requires a DNS name or IP address for a compute."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name of a compute resource. Amazon GameLift Servers requires a DNS name or IP address for a compute."""

    compute_status: Optional[ComputeStatusOrStr] = Field(default=UNSET, alias="ComputeStatus")
    """Current status of the compute. A compute must have an ACTIVE status to host game sessions. Valid values include
    PENDING, ACTIVE, TERMINATING, and IMPAIRED. While the ComputeStatus enum type is valid for Container based servers,
    the result may also include other non-enumerated string values such as "Active" for fleets which are not
    Container-based."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The name of the custom location you added to the fleet that this compute resource resides in."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    operating_system: Optional[OperatingSystemComputeOrStr] = Field(default=UNSET, alias="OperatingSystem")
    """The type of operating system on the compute resource. Amazon Linux 2 (AL2) will reach end of support on
    6/30/2026. See more details in the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use server SDK
    version 4.x for Amazon GameLift Servers, first update the game server build to server SDK 5.x, and then deploy to
    AL2023 instances. See Migrate to server SDK version 5."""

    type_: Optional[TypeComputeOrStr] = Field(default=UNSET, alias="Type")
    """The Amazon EC2 instance type that the fleet uses. For registered computes in an Amazon GameLift Servers Anywhere
    fleet, this property is empty."""

    game_lift_service_sdk_endpoint: Optional[str] = Field(default=UNSET, alias="GameLiftServiceSdkEndpoint")
    """The Amazon GameLift Servers SDK endpoint connection for a registered compute resource in an Anywhere fleet. The
    game servers on the compute use this endpoint to connect to the Amazon GameLift Servers service."""

    game_lift_agent_endpoint: Optional[str] = Field(default=UNSET, alias="GameLiftAgentEndpoint")
    """The endpoint of the Amazon GameLift Servers Agent."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The InstanceID of the EC2 instance that is hosting the compute."""

    container_attributes: Optional[list[ContainerAttribute]] = Field(default=UNSET, alias="ContainerAttributes")
    """A set of attributes for each container in the compute."""

    game_server_container_group_definition_arn: Optional[str] = Field(
        default=UNSET, alias="GameServerContainerGroupDefinitionArn"
    )
    """The game server container group definition for the compute."""


class ComputeDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    compute_name: NotRequired[str]
    compute_arn: NotRequired[str]
    ip_address: NotRequired[str]
    dns_name: NotRequired[str]
    compute_status: NotRequired[ComputeStatusOrStr]
    location: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    operating_system: NotRequired[OperatingSystemComputeOrStr]
    type_: NotRequired[TypeComputeOrStr]
    game_lift_service_sdk_endpoint: NotRequired[str]
    game_lift_agent_endpoint: NotRequired[str]
    instance_id: NotRequired[str]
    container_attributes: NotRequired[list[ContainerAttributeDict]]
    game_server_container_group_definition_arn: NotRequired[str]
