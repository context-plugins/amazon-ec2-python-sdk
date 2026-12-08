from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Location(str, Enum):
    """Only supported for volumes in Local Zones. If the source volume is not in a Local Zone, omit this parameter. To
    create a local snapshot in the same Local Zone as the source volume, specify local. To create a regional snapshot in
    the parent Region of the Local Zone, specify regional or omit this parameter. Default value: regional"""

    REGIONAL = "regional"
    LOCAL = "local"

    __str__ = str.__str__


LocationOrStr: TypeAlias = Annotated[Location | str, open_enum_validator(Location)]
