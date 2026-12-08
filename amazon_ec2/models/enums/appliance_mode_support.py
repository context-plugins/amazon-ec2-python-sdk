from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplianceModeSupport(str, Enum):
    """Indicates whether appliance mode support is enabled."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


ApplianceModeSupportOrStr: TypeAlias = Annotated[ApplianceModeSupport | str, open_enum_validator(ApplianceModeSupport)]
