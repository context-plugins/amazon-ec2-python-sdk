from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpSource(str, Enum):
    """The source that allocated the IP address space. byoip or amazon indicates public IP address space allocated by
    Amazon or space that you have allocated with Bring your own IP (BYOIP). none indicates private space."""

    AMAZON = "amazon"
    BYOIP = "byoip"
    NONE = "none"

    __str__ = str.__str__


IpSourceOrStr: TypeAlias = Annotated[IpSource | str, open_enum_validator(IpSource)]
