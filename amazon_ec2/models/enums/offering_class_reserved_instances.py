from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferingClassReservedInstances(str, Enum):
    """The offering class of the Reserved Instance."""

    STANDARD = "standard"
    CONVERTIBLE = "convertible"

    __str__ = str.__str__


OfferingClassReservedInstancesOrStr: TypeAlias = Annotated[
    OfferingClassReservedInstances | str, open_enum_validator(OfferingClassReservedInstances)
]
