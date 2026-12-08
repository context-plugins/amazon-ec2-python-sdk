from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReservationValue(SdkBaseModel):
    hourly_price: Optional[str] = Field(default=UNSET, alias="HourlyPrice")
    """The hourly rate of the reservation."""

    remaining_total_value: Optional[str] = Field(default=UNSET, alias="RemainingTotalValue")
    """The balance of the total value (the sum of remainingUpfrontValue + hourlyPrice * number of hours remaining)."""

    remaining_upfront_value: Optional[str] = Field(default=UNSET, alias="RemainingUpfrontValue")
    """The remaining upfront cost of the reservation."""


class ReservationValueDict(TypedDict):
    hourly_price: NotRequired[str]
    remaining_total_value: NotRequired[str]
    remaining_upfront_value: NotRequired[str]
