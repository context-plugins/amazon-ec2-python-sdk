from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VirtualizationType(str, Enum):
    """The type of virtualization of the AMI."""

    HVM = "hvm"
    PARAVIRTUAL = "paravirtual"

    __str__ = str.__str__


VirtualizationTypeOrStr: TypeAlias = Annotated[VirtualizationType | str, open_enum_validator(VirtualizationType)]
