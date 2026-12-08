from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransportProtocolVariantYsdnvu(str, Enum):
    """The transport protocol to be used by the VPN session. Default value: udp"""

    TCP = "tcp"
    UDP = "udp"

    __str__ = str.__str__


TransportProtocolVariantYsdnvuOrStr: TypeAlias = Annotated[
    TransportProtocolVariantYsdnvu | str, open_enum_validator(TransportProtocolVariantYsdnvu)
]
