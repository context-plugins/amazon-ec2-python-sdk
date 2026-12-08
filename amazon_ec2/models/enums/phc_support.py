from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhcSupport(str, Enum):
    """Indicates whether a local Precision Time Protocol (PTP) hardware clock (PHC) is supported."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"

    __str__ = str.__str__


PhcSupportOrStr: TypeAlias = Annotated[PhcSupport | str, open_enum_validator(PhcSupport)]
