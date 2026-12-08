from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplyCancellationCharges(str, Enum):
    """Specifies the cancellation charge type to apply when cancelling a future-dated Capacity Reservation during its
    commitment duration. Possible values include commitment-wind-down, which continues billing for the remaining
    commitment duration without delivering capacity."""

    COMMITMENT_WIND_DOWN = "commitment-wind-down"

    __str__ = str.__str__


ApplyCancellationChargesOrStr: TypeAlias = Annotated[
    ApplyCancellationCharges | str, open_enum_validator(ApplyCancellationCharges)
]
