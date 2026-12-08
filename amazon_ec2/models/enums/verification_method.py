from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VerificationMethod(str, Enum):
    """The method for verifying control of a public IP address range. Defaults to remarks-x509 if not specified. This
    option only applies to IPv4 and IPv6 pools in the public scope."""

    REMARKS_X509 = "remarks-x509"
    DNS_TOKEN = "dns-token"

    __str__ = str.__str__


VerificationMethodOrStr: TypeAlias = Annotated[VerificationMethod | str, open_enum_validator(VerificationMethod)]
