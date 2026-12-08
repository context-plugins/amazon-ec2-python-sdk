from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DnsSupportVariantBgusuy(str, Enum):
    """Enable or disable DNS support. The default is enable."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DnsSupportVariantBgusuyOrStr: TypeAlias = Annotated[
    DnsSupportVariantBgusuy | str, open_enum_validator(DnsSupportVariantBgusuy)
]
