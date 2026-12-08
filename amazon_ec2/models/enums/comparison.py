from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Comparison(str, Enum):
    """The comparison operator to use for the filter."""

    EQUALS = "equals"
    IN = "in"

    __str__ = str.__str__


ComparisonOrStr: TypeAlias = Annotated[Comparison | str, open_enum_validator(Comparison)]
