from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVpnConnection(str, Enum):
    """The type of VPN connection."""

    IPSEC_1 = "ipsec.1"

    __str__ = str.__str__


TypeVpnConnectionOrStr: TypeAlias = Annotated[TypeVpnConnection | str, open_enum_validator(TypeVpnConnection)]
