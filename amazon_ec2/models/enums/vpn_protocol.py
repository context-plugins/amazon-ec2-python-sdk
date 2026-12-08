from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpnProtocol(str, Enum):
    """The protocol used by the VPN session."""

    OPENVPN = "openvpn"

    __str__ = str.__str__


VpnProtocolOrStr: TypeAlias = Annotated[VpnProtocol | str, open_enum_validator(VpnProtocol)]
