from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedVirtualizationType(str, Enum):
    HVM = "hvm"
    PARAVIRTUAL = "paravirtual"

    __str__ = str.__str__


SupportedVirtualizationTypeOrStr: TypeAlias = Annotated[
    SupportedVirtualizationType | str, open_enum_validator(SupportedVirtualizationType)
]
