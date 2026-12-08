from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CancellationType(str, Enum):
    """The type of cancellation charge. Possible values include commitment-wind-down."""

    COMMITMENT_WIND_DOWN = "commitment-wind-down"

    __str__ = str.__str__


CancellationTypeOrStr: TypeAlias = Annotated[CancellationType | str, open_enum_validator(CancellationType)]
