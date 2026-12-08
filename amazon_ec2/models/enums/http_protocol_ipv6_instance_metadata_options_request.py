from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpProtocolIpv6InstanceMetadataOptionsRequest(str, Enum):
    """Enables or disables the IPv6 endpoint for the instance metadata service. Default: disabled"""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpProtocolIpv6InstanceMetadataOptionsRequestOrStr: TypeAlias = Annotated[
    HttpProtocolIpv6InstanceMetadataOptionsRequest | str,
    open_enum_validator(HttpProtocolIpv6InstanceMetadataOptionsRequest),
]
