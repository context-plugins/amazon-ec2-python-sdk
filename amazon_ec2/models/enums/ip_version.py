from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpVersion(str, Enum):
    """The IP version used for the health check."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpVersionOrStr: TypeAlias = Annotated[IpVersion | str, open_enum_validator(IpVersion)]
