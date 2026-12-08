from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_modification_quote import (
    CapacityReservationModificationQuote,
    CapacityReservationModificationQuoteDict,
)


class DescribeCapacityReservationDateChangeQuotesResult(SdkBaseModel):
    capacity_reservation_modification_quotes: Optional[list[CapacityReservationModificationQuote]] = Field(
        default=UNSET, alias="CapacityReservationModificationQuotes"
    )
    """Information about the Capacity Reservation date change quotes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityReservationDateChangeQuotesResultDict(TypedDict):
    capacity_reservation_modification_quotes: NotRequired[list[CapacityReservationModificationQuoteDict]]
    next_token: NotRequired[str]
