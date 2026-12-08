from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SnapshotLocation(str, Enum):
    """Only supported for instances in Local Zones and for instances on Outposts that support local snapshots. If the
    source instance is not in one of these locations, omit this parameter. The Amazon S3 location where the snapshots
    will be stored. To create local snapshots in the same Local Zone or on the same Outpost as the source instance,
    specify local. To create regional snapshots in the parent Region of the Local Zone or Outpost, specify regional. If
    the source instance is in a Local Zone and you omit this parameter, regional snapshots are created in the parent
    Region of the Local Zone. If the s"""

    REGIONAL = "regional"
    LOCAL = "local"

    __str__ = str.__str__


SnapshotLocationOrStr: TypeAlias = Annotated[SnapshotLocation | str, open_enum_validator(SnapshotLocation)]
