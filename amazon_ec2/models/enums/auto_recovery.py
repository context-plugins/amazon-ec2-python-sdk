from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRecovery(str, Enum):
    """Provides information on the current automatic recovery behavior of your instance."""

    DISABLED = "disabled"
    DEFAULT = "default"

    __str__ = str.__str__


AutoRecoveryOrStr: TypeAlias = Annotated[AutoRecovery | str, open_enum_validator(AutoRecovery)]
