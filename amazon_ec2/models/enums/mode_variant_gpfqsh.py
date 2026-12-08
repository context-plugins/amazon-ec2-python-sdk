from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeVariantGpfqsh(str, Enum):
    """The encryption mode for the account encryption control configuration."""

    UNMANAGED = "unmanaged"
    ATTEMPT_MONITOR = "attempt-monitor"
    ATTEMPT_ENFORCE = "attempt-enforce"

    __str__ = str.__str__


ModeVariantGpfqshOrStr: TypeAlias = Annotated[ModeVariantGpfqsh | str, open_enum_validator(ModeVariantGpfqsh)]
