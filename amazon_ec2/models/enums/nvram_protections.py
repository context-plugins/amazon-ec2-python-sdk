from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NvramProtections(str, Enum):
    """Indicates whether NVRAM Protections was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


NvramProtectionsOrStr: TypeAlias = Annotated[NvramProtections | str, open_enum_validator(NvramProtections)]
