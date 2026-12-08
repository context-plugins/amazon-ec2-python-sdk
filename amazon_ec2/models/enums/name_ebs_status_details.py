from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameEbsStatusDetails(str, Enum):
    """The name of the attached EBS status check."""

    REACHABILITY = "reachability"

    __str__ = str.__str__


NameEbsStatusDetailsOrStr: TypeAlias = Annotated[NameEbsStatusDetails | str, open_enum_validator(NameEbsStatusDetails)]
