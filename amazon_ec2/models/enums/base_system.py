from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BaseSystem(str, Enum):
    """Indicates whether Base System was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


BaseSystemOrStr: TypeAlias = Annotated[BaseSystem | str, open_enum_validator(BaseSystem)]
