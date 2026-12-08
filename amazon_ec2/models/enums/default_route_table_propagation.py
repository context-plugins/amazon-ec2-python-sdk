from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultRouteTablePropagation(str, Enum):
    """Enable or disable automatic propagation of routes to the default propagation route table. Enabled by default."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DefaultRouteTablePropagationOrStr: TypeAlias = Annotated[
    DefaultRouteTablePropagation | str, open_enum_validator(DefaultRouteTablePropagation)
]
