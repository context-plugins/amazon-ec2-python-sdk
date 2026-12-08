from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersistRoutes(str, Enum):
    """Indicates whether routes should be persisted after all BGP sessions are terminated."""

    ENABLE = "enable"
    DISABLE = "disable"
    RESET = "reset"

    __str__ = str.__str__


PersistRoutesOrStr: TypeAlias = Annotated[PersistRoutes | str, open_enum_validator(PersistRoutes)]
