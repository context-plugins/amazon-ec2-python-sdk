from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_modification_quote import (
    CapacityReservationModificationQuote,
    CapacityReservationModificationQuoteDict,
)


class CreateCapacityReservationDateChangeQuoteResult(SdkBaseModel):
    capacity_reservation_modification_quote: Optional[CapacityReservationModificationQuote] = Field(
        default=UNSET, alias="CapacityReservationModificationQuote"
    )


class CreateCapacityReservationDateChangeQuoteResultDict(TypedDict):
    capacity_reservation_modification_quote: NotRequired[CapacityReservationModificationQuoteDict]
