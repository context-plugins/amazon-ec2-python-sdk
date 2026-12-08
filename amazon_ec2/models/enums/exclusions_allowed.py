from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExclusionsAllowed(str, Enum):
    """Determines if exclusions are allowed. If you have enabled VPC BPA at the Organization level, exclusions may be
    not-allowed. Otherwise, they are allowed."""

    ALLOWED = "allowed"
    NOT_ALLOWED = "not-allowed"

    __str__ = str.__str__


ExclusionsAllowedOrStr: TypeAlias = Annotated[ExclusionsAllowed | str, open_enum_validator(ExclusionsAllowed)]
