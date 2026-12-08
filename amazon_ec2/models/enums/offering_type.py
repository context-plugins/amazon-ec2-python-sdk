from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferingType(str, Enum):
    """The Reserved Instance offering type. If you are using tools that predate the 2011-11-01 API version, you only
    have access to the Medium Utilization Reserved Instance offering type."""

    HEAVY_UTILIZATION = "Heavy Utilization"
    MEDIUM_UTILIZATION = "Medium Utilization"
    LIGHT_UTILIZATION = "Light Utilization"
    NO_UPFRONT = "No Upfront"
    PARTIAL_UPFRONT = "Partial Upfront"
    ALL_UPFRONT = "All Upfront"

    __str__ = str.__str__


OfferingTypeOrStr: TypeAlias = Annotated[OfferingType | str, open_enum_validator(OfferingType)]
