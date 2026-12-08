from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Igmpv2Support(str, Enum):
    """Specify whether to enable Internet Group Management Protocol (IGMP) version 2 for the transit gateway multicast
    domain."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


Igmpv2SupportOrStr: TypeAlias = Annotated[Igmpv2Support | str, open_enum_validator(Igmpv2Support)]
