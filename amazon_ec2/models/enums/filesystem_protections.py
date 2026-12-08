from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilesystemProtections(str, Enum):
    """Indicates whether Filesystem Protections was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


FilesystemProtectionsOrStr: TypeAlias = Annotated[
    FilesystemProtections | str, open_enum_validator(FilesystemProtections)
]
