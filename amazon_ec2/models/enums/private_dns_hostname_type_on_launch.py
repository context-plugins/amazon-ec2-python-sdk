from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrivateDnsHostnameTypeOnLaunch(str, Enum):
    """The type of hostname to assign to instances in the subnet at launch. For IPv4-only and dual-stack (IPv4 and IPv6)
    subnets, an instance DNS name can be based on the instance IPv4 address (ip-name) or the instance ID
    (resource-name). For IPv6 only subnets, an instance DNS name must be based on the instance ID (resource-name)."""

    IP_NAME = "ip-name"
    RESOURCE_NAME = "resource-name"

    __str__ = str.__str__


PrivateDnsHostnameTypeOnLaunchOrStr: TypeAlias = Annotated[
    PrivateDnsHostnameTypeOnLaunch | str, open_enum_validator(PrivateDnsHostnameTypeOnLaunch)
]
