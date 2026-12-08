from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressFamilyAmazonElasticComputeCloudIpamPrefixListResolverApi(str, Enum):
    """The address family for the IPAM prefix list resolver. Valid values are ipv4 and ipv6. You must create separate
    resolvers for IPv4 and IPv6 CIDRs as they cannot be mixed in the same resolver."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


AddressFamilyAmazonElasticComputeCloudIpamPrefixListResolverApiOrStr: TypeAlias = Annotated[
    AddressFamilyAmazonElasticComputeCloudIpamPrefixListResolverApi | str,
    open_enum_validator(AddressFamilyAmazonElasticComputeCloudIpamPrefixListResolverApi),
]
