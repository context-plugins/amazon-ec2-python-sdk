from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppleInternal(str, Enum):
    """Indicates whether Apple Internal was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AppleInternalOrStr: TypeAlias = Annotated[AppleInternal | str, open_enum_validator(AppleInternal)]
