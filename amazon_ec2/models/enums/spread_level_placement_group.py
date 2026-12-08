from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SpreadLevelPlacementGroup(str, Enum):
    """The spread level for the placement group. Only Outpost placement groups can be spread across hosts."""

    HOST = "host"
    RACK = "rack"

    __str__ = str.__str__


SpreadLevelPlacementGroupOrStr: TypeAlias = Annotated[
    SpreadLevelPlacementGroup | str, open_enum_validator(SpreadLevelPlacementGroup)
]
