from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_cancellation_quote import (
    CapacityReservationCancellationQuote,
    CapacityReservationCancellationQuoteDict,
)


class CreateCapacityReservationCancellationQuoteResult(SdkBaseModel):
    capacity_reservation_cancellation_quote: Optional[CapacityReservationCancellationQuote] = Field(
        default=UNSET, alias="CapacityReservationCancellationQuote"
    )


class CreateCapacityReservationCancellationQuoteResultDict(TypedDict):
    capacity_reservation_cancellation_quote: NotRequired[CapacityReservationCancellationQuoteDict]
