from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.update_status_describe_fleet_port_settings_output import UpdateStatusDescribeFleetPortSettingsOutputOrStr
from .ip_permission import IpPermission, IpPermissionDict


class DescribeFleetPortSettingsOutput(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet that was requested."""

    fleet_arn: Optional[str] = Field(default=UNSET, alias="FleetArn")
    """The Amazon Resource Name (ARN) that is assigned to a Amazon GameLift Servers fleet resource and uniquely
    identifies it. ARNs are unique across all Regions. Format is
    arn:aws:gamelift:::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912."""

    inbound_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="InboundPermissions")
    """The port settings for the requested fleet ID."""

    update_status: Optional[UpdateStatusDescribeFleetPortSettingsOutputOrStr] = Field(
        default=UNSET, alias="UpdateStatus"
    )
    """The current status of updates to the fleet's port settings in the requested fleet location. A status of
    PENDING_UPDATE indicates that an update was requested for the fleet but has not yet been completed for the
    location."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The requested fleet location, expressed as an Amazon Web Services Region code, such as us-west-2."""


class DescribeFleetPortSettingsOutputDict(TypedDict):
    fleet_id: NotRequired[str]
    fleet_arn: NotRequired[str]
    inbound_permissions: NotRequired[list[IpPermissionDict]]
    update_status: NotRequired[UpdateStatusDescribeFleetPortSettingsOutputOrStr]
    location: NotRequired[str]
