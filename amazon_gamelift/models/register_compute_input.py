from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterComputeInput(SdkBaseModel):
    fleet_id: str = Field(alias="FleetId")
    """A unique identifier for the fleet to register the compute to. You can use either the fleet ID or ARN value."""

    compute_name: str = Field(alias="ComputeName")
    """A descriptive label for the compute resource."""

    certificate_path: Optional[str] = Field(default=UNSET, alias="CertificatePath")
    """The path to a TLS certificate on your compute resource. Amazon GameLift Servers doesn't validate the path and
    certificate."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name of the compute resource. Amazon GameLift Servers requires either a DNS name or IP address."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address of the compute resource. Amazon GameLift Servers requires either a DNS name or IP address. When
    registering an Anywhere fleet, an IP address is required."""

    location: Optional[str] = Field(default=UNSET, alias="Location")
    """The name of a custom location to associate with the compute resource being registered. This parameter is required
    when registering a compute for an Anywhere fleet."""


class RegisterComputeInputDict(TypedDict):
    fleet_id: str
    compute_name: str
    certificate_path: NotRequired[str]
    dns_name: NotRequired[str]
    ip_address: NotRequired[str]
    location: NotRequired[str]
