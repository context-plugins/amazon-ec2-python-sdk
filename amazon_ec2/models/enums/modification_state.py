from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModificationState(str, Enum):
    """The current modification state of the appliance."""

    MODIFYING = "modifying"
    COMPLETED = "completed"
    FAILED = "failed"

    __str__ = str.__str__


ModificationStateOrStr: TypeAlias = Annotated[ModificationState | str, open_enum_validator(ModificationState)]
