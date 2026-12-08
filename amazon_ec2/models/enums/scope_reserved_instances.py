from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeReservedInstances(str, Enum):
    """The scope of the Reserved Instance."""

    AVAILABILITY_ZONE = "Availability Zone"
    REGION = "Region"

    __str__ = str.__str__


ScopeReservedInstancesOrStr: TypeAlias = Annotated[
    ScopeReservedInstances | str, open_enum_validator(ScopeReservedInstances)
]
