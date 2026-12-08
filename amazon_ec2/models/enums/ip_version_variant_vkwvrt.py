from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpVersionVariantVkwvrt(str, Enum):
    """The IP version to use for the health check. Valid values: ipv4 and ipv6."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpVersionVariantVkwvrtOrStr: TypeAlias = Annotated[
    IpVersionVariantVkwvrt | str, open_enum_validator(IpVersionVariantVkwvrt)
]
