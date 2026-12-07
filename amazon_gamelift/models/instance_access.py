from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operating_system_instance_access import OperatingSystemInstanceAccessOrStr
from .instance_credentials import InstanceCredentials, InstanceCredentialsDict


class InstanceAccess(SdkBaseModel):
    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """A unique identifier for the fleet containing the instance to be accessed."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """A unique identifier for the instance to be accessed."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """IP address assigned to the instance."""

    operating_system: Optional[OperatingSystemInstanceAccessOrStr] = Field(default=UNSET, alias="OperatingSystem")
    """Operating system that is running on the instance."""

    credentials: Optional[InstanceCredentials] = Field(default=UNSET, alias="Credentials")


class InstanceAccessDict(TypedDict):
    fleet_id: NotRequired[str]
    instance_id: NotRequired[str]
    ip_address: NotRequired[str]
    operating_system: NotRequired[OperatingSystemInstanceAccessOrStr]
    credentials: NotRequired[InstanceCredentialsDict]
