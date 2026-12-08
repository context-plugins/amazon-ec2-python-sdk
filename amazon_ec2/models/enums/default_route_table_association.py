from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultRouteTableAssociation(str, Enum):
    """Enable or disable automatic association with the default association route table. Enabled by default."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DefaultRouteTableAssociationOrStr: TypeAlias = Annotated[
    DefaultRouteTableAssociation | str, open_enum_validator(DefaultRouteTableAssociation)
]
