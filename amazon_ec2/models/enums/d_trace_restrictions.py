from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DTraceRestrictions(str, Enum):
    """Indicates whether Dtrace Restrictions was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


DTraceRestrictionsOrStr: TypeAlias = Annotated[DTraceRestrictions | str, open_enum_validator(DTraceRestrictions)]
