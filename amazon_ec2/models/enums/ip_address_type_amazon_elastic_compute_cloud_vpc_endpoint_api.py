from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeAmazonElasticComputeCloudVpcEndpointApi(str, Enum):
    """The IP address type for the endpoint."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeAmazonElasticComputeCloudVpcEndpointApiOrStr: TypeAlias = Annotated[
    IpAddressTypeAmazonElasticComputeCloudVpcEndpointApi | str,
    open_enum_validator(IpAddressTypeAmazonElasticComputeCloudVpcEndpointApi),
]
