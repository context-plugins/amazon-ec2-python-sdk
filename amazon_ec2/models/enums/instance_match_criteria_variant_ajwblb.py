from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceMatchCriteriaVariantAjwblb(str, Enum):
    """Indicates the type of instance launches that the Capacity Reservation accepts. The options include: open - The
    Capacity Reservation automatically matches all instances that have matching attributes (instance type, platform, and
    Availability Zone). Instances that have matching attributes run in the Capacity Reservation automatically without
    specifying any additional parameters. targeted - The Capacity Reservation only accepts instances that have matching
    attributes (instance type, platform, and Availability Zone), and explicitly target the Capacity Reservation. This
    ensures that only permitted"""

    OPEN = "open"
    TARGETED = "targeted"

    __str__ = str.__str__


InstanceMatchCriteriaVariantAjwblbOrStr: TypeAlias = Annotated[
    InstanceMatchCriteriaVariantAjwblb | str, open_enum_validator(InstanceMatchCriteriaVariantAjwblb)
]
