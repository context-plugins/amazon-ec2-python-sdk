from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeIpamAddressHistoryRecord(str, Enum):
    """The type of the resource."""

    EIP = "eip"
    VPC = "vpc"
    SUBNET = "subnet"
    NETWORK_INTERFACE = "network-interface"
    INSTANCE = "instance"

    __str__ = str.__str__


ResourceTypeIpamAddressHistoryRecordOrStr: TypeAlias = Annotated[
    ResourceTypeIpamAddressHistoryRecord | str, open_enum_validator(ResourceTypeIpamAddressHistoryRecord)
]
