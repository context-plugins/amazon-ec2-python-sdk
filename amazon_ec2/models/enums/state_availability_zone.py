from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAvailabilityZone(str, Enum):
    """The state of the Availability Zone, Local Zone, or Wavelength Zone. The possible values are available,
    unavailable, and constrained."""

    AVAILABLE = "available"
    INFORMATION = "information"
    IMPAIRED = "impaired"
    UNAVAILABLE = "unavailable"
    CONSTRAINED = "constrained"

    __str__ = str.__str__


StateAvailabilityZoneOrStr: TypeAlias = Annotated[
    StateAvailabilityZone | str, open_enum_validator(StateAvailabilityZone)
]
