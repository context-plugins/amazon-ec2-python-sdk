from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MulticastSupport(str, Enum):
    """Indicates whether multicast is enabled on the transit gateway"""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


MulticastSupportOrStr: TypeAlias = Annotated[MulticastSupport | str, open_enum_validator(MulticastSupport)]
