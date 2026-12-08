from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoPlacement(str, Enum):
    """Indicates whether the host accepts any untargeted instance launches that match its instance type configuration,
    or if it only accepts Host tenancy instance launches that specify its unique host ID. For more information, see
    Understanding auto-placement and affinity in the Amazon EC2 User Guide. Default: off"""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


AutoPlacementOrStr: TypeAlias = Annotated[AutoPlacement | str, open_enum_validator(AutoPlacement)]
