from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnaSupport(str, Enum):
    """Indicates whether Elastic Network Adapter (ENA) is supported."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"
    REQUIRED = "required"

    __str__ = str.__str__


EnaSupportOrStr: TypeAlias = Annotated[EnaSupport | str, open_enum_validator(EnaSupport)]
