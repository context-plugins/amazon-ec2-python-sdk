from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTier(str, Enum):
    """The storage tier in which the snapshot is stored. standard indicates that the snapshot is stored in the standard
    snapshot storage tier and that it is ready for use. archive indicates that the snapshot is currently archived and
    that it must be restored before it can be used."""

    ARCHIVE = "archive"
    STANDARD = "standard"

    __str__ = str.__str__


StorageTierOrStr: TypeAlias = Annotated[StorageTier | str, open_enum_validator(StorageTier)]
