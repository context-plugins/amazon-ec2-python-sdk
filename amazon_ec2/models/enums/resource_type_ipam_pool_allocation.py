from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeIpamPoolAllocation(str, Enum):
    """The type of the resource."""

    IPAM_POOL = "ipam-pool"
    VPC = "vpc"
    EC2_PUBLIC_IPV4_POOL = "ec2-public-ipv4-pool"
    CUSTOM = "custom"
    SUBNET = "subnet"
    EIP = "eip"
    ANYCAST_IP_LIST = "anycast-ip-list"

    __str__ = str.__str__


ResourceTypeIpamPoolAllocationOrStr: TypeAlias = Annotated[
    ResourceTypeIpamPoolAllocation | str, open_enum_validator(ResourceTypeIpamPoolAllocation)
]
