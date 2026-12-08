from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChronologicalOrder(str, Enum):
    """The chronological order to return results in. Valid values: forward | reverse."""

    FORWARD = "forward"
    REVERSE = "reverse"

    __str__ = str.__str__


ChronologicalOrderOrStr: TypeAlias = Annotated[ChronologicalOrder | str, open_enum_validator(ChronologicalOrder)]
