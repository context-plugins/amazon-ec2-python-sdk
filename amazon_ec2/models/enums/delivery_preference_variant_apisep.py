from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeliveryPreferenceVariantApisep(str, Enum):
    """Required for future-dated Capacity Reservations only. To create a Capacity Reservation for immediate use, omit
    this parameter. Indicates that the requested capacity will be delivered in addition to any running instances or
    reserved capacity that you have in your account at the requested date and time. The only supported value is
    incremental."""

    FIXED = "fixed"
    INCREMENTAL = "incremental"

    __str__ = str.__str__


DeliveryPreferenceVariantApisepOrStr: TypeAlias = Annotated[
    DeliveryPreferenceVariantApisep | str, open_enum_validator(DeliveryPreferenceVariantApisep)
]
