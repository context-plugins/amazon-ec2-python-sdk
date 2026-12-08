from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterfaceProtocol(str, Enum):
    """The interface protocol. Valid values are VLAN and GRE."""

    VLAN = "VLAN"
    GRE = "GRE"

    __str__ = str.__str__


InterfaceProtocolOrStr: TypeAlias = Annotated[InterfaceProtocol | str, open_enum_validator(InterfaceProtocol)]
