from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTierWithoutStandard(str, Enum):
    """The name of the storage tier. You must specify archive."""

    ARCHIVE = "archive"

    __str__ = str.__str__


StorageTierWithoutStandardOrStr: TypeAlias = Annotated[
    StorageTierWithoutStandard | str, open_enum_validator(StorageTierWithoutStandard)
]
