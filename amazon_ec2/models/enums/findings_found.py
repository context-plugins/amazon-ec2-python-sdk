from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingsFound(str, Enum):
    """Indicates whether there are findings."""

    TRUE = "true"
    FALSE = "false"
    UNKNOWN = "unknown"

    __str__ = str.__str__


FindingsFoundOrStr: TypeAlias = Annotated[FindingsFound | str, open_enum_validator(FindingsFound)]
