from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoPlacementVariantQpcett(str, Enum):
    """Specify whether to enable or disable auto-placement."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


AutoPlacementVariantQpcettOrStr: TypeAlias = Annotated[
    AutoPlacementVariantQpcett | str, open_enum_validator(AutoPlacementVariantQpcett)
]
