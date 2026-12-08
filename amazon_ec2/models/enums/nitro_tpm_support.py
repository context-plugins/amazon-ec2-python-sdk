from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NitroTpmSupport(str, Enum):
    """Indicates whether NitroTPM is supported."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"

    __str__ = str.__str__


NitroTpmSupportOrStr: TypeAlias = Annotated[NitroTpmSupport | str, open_enum_validator(NitroTpmSupport)]
