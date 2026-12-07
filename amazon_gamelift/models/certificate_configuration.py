from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.certificate_type import CertificateTypeOrStr


class CertificateConfiguration(SdkBaseModel):
    certificate_type: CertificateTypeOrStr = Field(alias="CertificateType")
    """Indicates whether a TLS/SSL certificate is generated for a fleet. Valid values include: GENERATED - Generate a
    TLS/SSL certificate for this fleet. DISABLED - (default) Do not generate a TLS/SSL certificate for this fleet."""


class CertificateConfigurationDict(TypedDict):
    certificate_type: CertificateTypeOrStr
