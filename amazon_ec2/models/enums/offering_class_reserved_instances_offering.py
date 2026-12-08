from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferingClassReservedInstancesOffering(str, Enum):
    """If convertible it can be exchanged for Reserved Instances of the same or higher monetary value, with different
    configurations. If standard, it is not possible to perform an exchange."""

    STANDARD = "standard"
    CONVERTIBLE = "convertible"

    __str__ = str.__str__


OfferingClassReservedInstancesOfferingOrStr: TypeAlias = Annotated[
    OfferingClassReservedInstancesOffering | str, open_enum_validator(OfferingClassReservedInstancesOffering)
]
