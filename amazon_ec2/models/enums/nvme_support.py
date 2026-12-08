from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NvmeSupport(str, Enum):
    """Indicates whether non-volatile memory express (NVMe) is supported."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"
    REQUIRED = "required"

    __str__ = str.__str__


NvmeSupportOrStr: TypeAlias = Annotated[NvmeSupport | str, open_enum_validator(NvmeSupport)]
