from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptInStatus(str, Enum):
    """For Availability Zones, this parameter always has the value of opt-in-not-required. For Local Zones and
    Wavelength Zones, this parameter is the opt-in status. The possible values are opted-in and not-opted-in."""

    OPT_IN_NOT_REQUIRED = "opt-in-not-required"
    OPTED_IN = "opted-in"
    NOT_OPTED_IN = "not-opted-in"

    __str__ = str.__str__


OptInStatusOrStr: TypeAlias = Annotated[OptInStatus | str, open_enum_validator(OptInStatus)]
