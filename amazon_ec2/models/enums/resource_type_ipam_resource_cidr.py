from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeIpamResourceCidr(str, Enum):
    """The type of IPAM resource."""

    VPC = "vpc"
    SUBNET = "subnet"
    EIP = "eip"
    PUBLIC_IPV4_POOL = "public-ipv4-pool"
    IPV6_POOL = "ipv6-pool"
    ENI = "eni"
    ANYCAST_IP_LIST = "anycast-ip-list"

    __str__ = str.__str__


ResourceTypeIpamResourceCidrOrStr: TypeAlias = Annotated[
    ResourceTypeIpamResourceCidr | str, open_enum_validator(ResourceTypeIpamResourceCidr)
]
