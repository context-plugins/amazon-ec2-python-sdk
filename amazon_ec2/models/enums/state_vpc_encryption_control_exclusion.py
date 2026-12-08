from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpcEncryptionControlExclusion(str, Enum):
    """The current state of the exclusion configuration."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


StateVpcEncryptionControlExclusionOrStr: TypeAlias = Annotated[
    StateVpcEncryptionControlExclusion | str, open_enum_validator(StateVpcEncryptionControlExclusion)
]
