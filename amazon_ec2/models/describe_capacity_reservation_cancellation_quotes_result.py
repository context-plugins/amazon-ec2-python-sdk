from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_cancellation_quote import (
    CapacityReservationCancellationQuote,
    CapacityReservationCancellationQuoteDict,
)


class DescribeCapacityReservationCancellationQuotesResult(SdkBaseModel):
    capacity_reservation_cancellation_quotes: Optional[list[CapacityReservationCancellationQuote]] = Field(
        default=UNSET, alias="CapacityReservationCancellationQuotes"
    )
    """Information about the Capacity Reservation cancellation quotes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityReservationCancellationQuotesResultDict(TypedDict):
    capacity_reservation_cancellation_quotes: NotRequired[list[CapacityReservationCancellationQuoteDict]]
    next_token: NotRequired[str]
