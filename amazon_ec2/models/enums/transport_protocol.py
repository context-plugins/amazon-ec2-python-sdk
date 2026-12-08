from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransportProtocol(str, Enum):
    """The transport protocol used by the Client VPN endpoint."""

    TCP = "tcp"
    UDP = "udp"

    __str__ = str.__str__


TransportProtocolOrStr: TypeAlias = Annotated[TransportProtocol | str, open_enum_validator(TransportProtocol)]
