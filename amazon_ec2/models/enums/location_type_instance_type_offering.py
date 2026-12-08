from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocationTypeInstanceTypeOffering(str, Enum):
    """The location type."""

    REGION = "region"
    AVAILABILITY_ZONE = "availability-zone"
    AVAILABILITY_ZONE_ID = "availability-zone-id"
    OUTPOST = "outpost"

    __str__ = str.__str__


LocationTypeInstanceTypeOfferingOrStr: TypeAlias = Annotated[
    LocationTypeInstanceTypeOffering | str, open_enum_validator(LocationTypeInstanceTypeOffering)
]
