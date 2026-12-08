from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DebuggingRestrictions(str, Enum):
    """Indicates whether Debugging Restrictions was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


DebuggingRestrictionsOrStr: TypeAlias = Annotated[
    DebuggingRestrictions | str, open_enum_validator(DebuggingRestrictions)
]
