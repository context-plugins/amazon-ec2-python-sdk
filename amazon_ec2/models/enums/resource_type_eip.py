from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeEip(str, Enum):
    """The resource type."""

    VPC = "vpc"
    SUBNET = "subnet"
    EIP = "eip"
    PUBLIC_IPV4_POOL = "public-ipv4-pool"
    IPV6_POOL = "ipv6-pool"
    ENI = "eni"
    ANYCAST_IP_LIST = "anycast-ip-list"

    __str__ = str.__str__


ResourceTypeEipOrStr: TypeAlias = Annotated[ResourceTypeEip | str, open_enum_validator(ResourceTypeEip)]
