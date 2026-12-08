from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeReservedInstancesOffering(str, Enum):
    """Whether the Reserved Instance is applied to instances in a Region or an Availability Zone."""

    AVAILABILITY_ZONE = "Availability Zone"
    REGION = "Region"

    __str__ = str.__str__


ScopeReservedInstancesOfferingOrStr: TypeAlias = Annotated[
    ScopeReservedInstancesOffering | str, open_enum_validator(ScopeReservedInstancesOffering)
]
