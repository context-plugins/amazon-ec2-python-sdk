from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressType(str, Enum):
    """The IP address type."""

    SERVICE_MANAGED_IP = "service-managed-ip"
    SERVICE_MANAGED_BYOIP = "service-managed-byoip"
    AMAZON_OWNED_EIP = "amazon-owned-eip"
    AMAZON_OWNED_CONTIG = "amazon-owned-contig"
    BYOIP = "byoip"
    EC2_PUBLIC_IP = "ec2-public-ip"
    ANYCAST_IP_LIST_IP = "anycast-ip-list-ip"

    __str__ = str.__str__


AddressTypeOrStr: TypeAlias = Annotated[AddressType | str, open_enum_validator(AddressType)]
