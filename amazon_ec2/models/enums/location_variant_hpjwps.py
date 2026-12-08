from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LocationVariantHpjwps(str, Enum):
    """Only supported for instances in Local Zones. If the source instance is not in a Local Zone, omit this parameter.
    To create local snapshots in the same Local Zone as the source instance, specify local. To create regional snapshots
    in the parent Region of the Local Zone, specify regional or omit this parameter. Default value: regional"""

    REGIONAL = "regional"
    LOCAL = "local"

    __str__ = str.__str__


LocationVariantHpjwpsOrStr: TypeAlias = Annotated[
    LocationVariantHpjwps | str, open_enum_validator(LocationVariantHpjwps)
]
