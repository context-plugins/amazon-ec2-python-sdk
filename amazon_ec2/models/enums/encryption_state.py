from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionState(str, Enum):
    """The current encryption state of the resource."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


EncryptionStateOrStr: TypeAlias = Annotated[EncryptionState | str, open_enum_validator(EncryptionState)]
