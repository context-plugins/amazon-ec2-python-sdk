from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdvertisementType(str, Enum):
    """The advertisement type of the route. Possible values: regional - The IP address is advertised from a single
    location (regional services such as Amazon EC2). global - The IP address is advertised from multiple global
    locations simultaneously (global services such as Amazon CloudFront)."""

    REGIONAL = "regional"
    GLOBAL = "global"

    __str__ = str.__str__


AdvertisementTypeOrStr: TypeAlias = Annotated[AdvertisementType | str, open_enum_validator(AdvertisementType)]
