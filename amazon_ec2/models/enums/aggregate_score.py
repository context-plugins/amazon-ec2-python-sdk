from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregateScore(str, Enum):
    """The score for all instance type and Availability Zone combinations in the request together. A high aggregate
    score with lower individual scores means that no single combination can support the full request, but the
    combinations together can."""

    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    UNSUPPORTED = "unsupported"

    __str__ = str.__str__


AggregateScoreOrStr: TypeAlias = Annotated[AggregateScore | str, open_enum_validator(AggregateScore)]
