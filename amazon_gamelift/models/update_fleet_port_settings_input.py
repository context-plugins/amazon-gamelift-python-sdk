from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict


class UpdateFleetPortSettingsInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to update port settings for. You can use either the fleet ID or ARN value."""

    inbound_permission_authorizations: Optional[list[IpPermission]] = Field(
        default=UNSET, alias="InboundPermissionAuthorizations"
    )
    """A collection of port settings to be added to the fleet resource."""

    inbound_permission_revocations: Optional[list[IpPermission]] = Field(
        default=UNSET, alias="InboundPermissionRevocations"
    )
    """A collection of port settings to be removed from the fleet resource."""


class UpdateFleetPortSettingsInputDict(TypedDict):
    fleet_id: str
    inbound_permission_authorizations: NotRequired[list[IpPermissionDict]]
    inbound_permission_revocations: NotRequired[list[IpPermissionDict]]
