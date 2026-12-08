from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocationType(str, Enum):
    """The location type. availability-zone - The Availability Zone. When you specify a location filter, it must be an
    Availability Zone for the current Region. availability-zone-id - The AZ ID. When you specify a location filter, it
    must be an AZ ID for the current Region. outpost - The Outpost ARN. When you specify a location filter, it must be
    an Outpost ARN for the current Region. region - The current Region. If you specify a location filter, it must match
    the current Region."""

    REGION = "region"
    AVAILABILITY_ZONE = "availability-zone"
    AVAILABILITY_ZONE_ID = "availability-zone-id"
    OUTPOST = "outpost"

    __str__ = str.__str__


LocationTypeOrStr: TypeAlias = Annotated[LocationType | str, open_enum_validator(LocationType)]
