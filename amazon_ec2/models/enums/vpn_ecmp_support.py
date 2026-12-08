from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpnEcmpSupport(str, Enum):
    """Enable or disable Equal Cost Multipath Protocol support. Enabled by default."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VpnEcmpSupportOrStr: TypeAlias = Annotated[VpnEcmpSupport | str, open_enum_validator(VpnEcmpSupport)]
