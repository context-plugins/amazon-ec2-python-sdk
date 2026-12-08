from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DnsRecordIpType(str, Enum):
    """The DNS records created for the endpoint."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    IPV6 = "ipv6"
    SERVICE_DEFINED = "service-defined"

    __str__ = str.__str__


DnsRecordIpTypeOrStr: TypeAlias = Annotated[DnsRecordIpType | str, open_enum_validator(DnsRecordIpType)]
