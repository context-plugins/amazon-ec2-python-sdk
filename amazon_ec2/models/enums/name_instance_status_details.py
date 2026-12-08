from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameInstanceStatusDetails(str, Enum):
    """The type of instance status."""

    REACHABILITY = "reachability"

    __str__ = str.__str__


NameInstanceStatusDetailsOrStr: TypeAlias = Annotated[
    NameInstanceStatusDetails | str, open_enum_validator(NameInstanceStatusDetails)
]
