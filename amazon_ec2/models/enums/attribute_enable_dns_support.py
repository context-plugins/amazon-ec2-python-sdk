from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeEnableDnsSupport(str, Enum):
    """The VPC attribute."""

    ENABLE_DNS_SUPPORT = "enableDnsSupport"
    ENABLE_DNS_HOSTNAMES = "enableDnsHostnames"
    ENABLE_NETWORK_ADDRESS_USAGE_METRICS = "enableNetworkAddressUsageMetrics"

    __str__ = str.__str__


AttributeEnableDnsSupportOrStr: TypeAlias = Annotated[
    AttributeEnableDnsSupport | str, open_enum_validator(AttributeEnableDnsSupport)
]
