from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Ipv6Support(str, Enum):
    """Indicates whether IPv6 support is disabled."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


Ipv6SupportOrStr: TypeAlias = Annotated[Ipv6Support | str, open_enum_validator(Ipv6Support)]
