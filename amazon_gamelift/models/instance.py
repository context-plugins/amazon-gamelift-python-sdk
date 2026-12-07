from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.operating_system_instance import OperatingSystemInstanceOrStr
from .enums.status_instance import StatusInstanceOrStr
from .enums.type_instance import TypeInstanceOrStr


class Instance(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that the instance belongs to."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """A unique identifier for the instance."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """IP address that is assigned to the instance."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS identifier assigned to the instance that is running the game session. Values have the following format:
    TLS-enabled fleets: ..amazongamelift.com. Non-TLS-enabled fleets: ec2-.compute.amazonaws.com. (See Amazon EC2
    Instance IP Addressing.) When connecting to a game session that is running on a TLS-enabled fleet, you must use the
    DNS name, not the IP address."""

    operating_system: Optional[OperatingSystemInstanceOrStr] = Field(default=UNSET, alias="OperatingSystem")
    """Operating system that is running on this EC2 instance. Amazon Linux 2 (AL2) will reach end of support on
    6/30/2026. See more details in the Amazon Linux 2 FAQs. For game servers that are hosted on AL2 and use server SDK
    version 4.x for Amazon GameLift Servers, first update the game server build to server SDK 5.x, and then deploy to
    AL2023 instances. See Migrate to server SDK version 5."""

    type_: Optional[TypeInstanceOrStr] = Field(default=UNSET, alias="Type")
    """EC2 instance type that defines the computing resources of this instance."""

    status: Optional[StatusInstanceOrStr] = Field(default=UNSET, alias="Status")
    """Current status of the instance. Possible statuses include the following: PENDING -- The instance is in the
    process of being created and launching server processes as defined in the fleet's run-time configuration. ACTIVE --
    The instance has been successfully created and at least one server process has successfully launched and reported
    back to Amazon GameLift Servers that it is ready to host a game session. The instance is now considered ready to
    host game sessions. TERMINATING -- The instance is in the process of shutting down. This may happen to reduce
    capacity during a scaling down event or"""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating when this data object was created. Format is a number expressed in Unix time as
    milliseconds (for example "1469498468.057")."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The fleet location of the instance, expressed as an Amazon Web Services Region code, such as us-west-2."""


class InstanceDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    instance_id: NotRequired[str]
    ip_address: NotRequired[str]
    dns_name: NotRequired[str]
    operating_system: NotRequired[OperatingSystemInstanceOrStr]
    type_: NotRequired[TypeInstanceOrStr]
    status: NotRequired[StatusInstanceOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    location: NotRequired[str]
