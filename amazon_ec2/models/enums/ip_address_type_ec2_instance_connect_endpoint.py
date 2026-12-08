from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeEc2InstanceConnectEndpoint(str, Enum):
    """The IP address type of the endpoint."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeEc2InstanceConnectEndpointOrStr: TypeAlias = Annotated[
    IpAddressTypeEc2InstanceConnectEndpoint | str, open_enum_validator(IpAddressTypeEc2InstanceConnectEndpoint)
]
