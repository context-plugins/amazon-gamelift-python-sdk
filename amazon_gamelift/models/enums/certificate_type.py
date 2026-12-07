from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CertificateType(str, Enum):
    """Indicates whether a TLS/SSL certificate is generated for a fleet. Valid values include: GENERATED - Generate a
    TLS/SSL certificate for this fleet. DISABLED - (default) Do not generate a TLS/SSL certificate for this fleet."""

    DISABLED = "DISABLED"
    GENERATED = "GENERATED"

    __str__ = str.__str__


CertificateTypeOrStr: TypeAlias = Annotated[CertificateType | str, open_enum_validator(CertificateType)]
