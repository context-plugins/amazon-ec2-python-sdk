from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CopyTagsFromSource(str, Enum):
    """Copies the tags from the specified volume to corresponding snapshot."""

    VOLUME = "volume"

    __str__ = str.__str__


CopyTagsFromSourceOrStr: TypeAlias = Annotated[CopyTagsFromSource | str, open_enum_validator(CopyTagsFromSource)]
