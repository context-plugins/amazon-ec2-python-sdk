from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Domain(str, Enum):
    """The network (vpc)."""

    VPC = "vpc"
    STANDARD = "standard"

    __str__ = str.__str__


DomainOrStr: TypeAlias = Annotated[Domain | str, open_enum_validator(Domain)]
