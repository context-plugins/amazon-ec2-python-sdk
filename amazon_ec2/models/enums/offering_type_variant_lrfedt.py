from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferingTypeVariantLrfedt(str, Enum):
    """The Reserved Instance offering type."""

    HEAVY_UTILIZATION = "Heavy Utilization"
    MEDIUM_UTILIZATION = "Medium Utilization"
    LIGHT_UTILIZATION = "Light Utilization"
    NO_UPFRONT = "No Upfront"
    PARTIAL_UPFRONT = "Partial Upfront"
    ALL_UPFRONT = "All Upfront"

    __str__ = str.__str__


OfferingTypeVariantLrfedtOrStr: TypeAlias = Annotated[
    OfferingTypeVariantLrfedt | str, open_enum_validator(OfferingTypeVariantLrfedt)
]
