from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DnsSupport(str, Enum):
    """Enable or disable DNS support. Enabled by default."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DnsSupportOrStr: TypeAlias = Annotated[DnsSupport | str, open_enum_validator(DnsSupport)]
