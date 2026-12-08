from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BgpStatus(str, Enum):
    """The BGP status."""

    UP = "up"
    DOWN = "down"

    __str__ = str.__str__


BgpStatusOrStr: TypeAlias = Annotated[BgpStatus | str, open_enum_validator(BgpStatus)]
