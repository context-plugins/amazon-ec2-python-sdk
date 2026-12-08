from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryPreference(str, Enum):
    """The delivery method for a future-dated Capacity Reservation. incremental indicates that the requested capacity is
    delivered in addition to any running instances and reserved capacity that you have in your account at the requested
    date and time."""

    FIXED = "fixed"
    INCREMENTAL = "incremental"

    __str__ = str.__str__


DeliveryPreferenceOrStr: TypeAlias = Annotated[DeliveryPreference | str, open_enum_validator(DeliveryPreference)]
