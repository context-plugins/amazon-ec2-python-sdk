from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpTokensNopreference(str, Enum):
    """Indicates whether IMDSv2 is required. optional – IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required – IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2."""

    OPTIONAL = "optional"
    REQUIRED = "required"
    NO_PREFERENCE = "no-preference"

    __str__ = str.__str__


HttpTokensNopreferenceOrStr: TypeAlias = Annotated[
    HttpTokensNopreference | str, open_enum_validator(HttpTokensNopreference)
]
