from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NitroEnclavesSupport(str, Enum):
    """Indicates whether Nitro Enclaves is supported."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"

    __str__ = str.__str__


NitroEnclavesSupportOrStr: TypeAlias = Annotated[NitroEnclavesSupport | str, open_enum_validator(NitroEnclavesSupport)]
