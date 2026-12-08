from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpProtocolIpv6InstanceMetadataOptionsResponse(str, Enum):
    """Indicates whether the IPv6 endpoint for the instance metadata service is enabled or disabled. Default:
    disabled"""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpProtocolIpv6InstanceMetadataOptionsResponseOrStr: TypeAlias = Annotated[
    HttpProtocolIpv6InstanceMetadataOptionsResponse | str,
    open_enum_validator(HttpProtocolIpv6InstanceMetadataOptionsResponse),
]
