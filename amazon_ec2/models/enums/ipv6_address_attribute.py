from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Ipv6AddressAttribute(str, Enum):
    """Public IPv6 addresses are those advertised on the internet from Amazon Web Services. Private IP addresses are not
    and cannot be advertised on the internet from Amazon Web Services."""

    PUBLIC = "public"
    PRIVATE = "private"

    __str__ = str.__str__


Ipv6AddressAttributeOrStr: TypeAlias = Annotated[Ipv6AddressAttribute | str, open_enum_validator(Ipv6AddressAttribute)]
