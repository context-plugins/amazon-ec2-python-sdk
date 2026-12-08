from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Aggregation(str, Enum):
    """The aggregation setting for the application status check. When set to included, the result of this check
    contributes to the instance-level application status. When set to excluded, the check runs independently and does
    not affect the instance-level status."""

    INCLUDED = "included"
    EXCLUDED = "excluded"

    __str__ = str.__str__


AggregationOrStr: TypeAlias = Annotated[Aggregation | str, open_enum_validator(Aggregation)]
