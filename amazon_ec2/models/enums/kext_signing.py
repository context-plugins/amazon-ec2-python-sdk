from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KextSigning(str, Enum):
    """Indicates whether Kext Signing was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


KextSigningOrStr: TypeAlias = Annotated[KextSigning | str, open_enum_validator(KextSigning)]
