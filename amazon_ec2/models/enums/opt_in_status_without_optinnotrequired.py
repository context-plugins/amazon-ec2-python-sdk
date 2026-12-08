from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptInStatusWithoutOptinnotrequired(str, Enum):
    """Indicates whether to opt in to the zone group. The only valid value is opted-in. You must contact Amazon Web
    Services Support to opt out of a Local Zone or Wavelength Zone group."""

    OPTED_IN = "opted-in"
    NOT_OPTED_IN = "not-opted-in"

    __str__ = str.__str__


OptInStatusWithoutOptinnotrequiredOrStr: TypeAlias = Annotated[
    OptInStatusWithoutOptinnotrequired | str, open_enum_validator(OptInStatusWithoutOptinnotrequired)
]
