from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_billing_request import (
    CapacityReservationBillingRequest,
    CapacityReservationBillingRequestDict,
)


class DescribeCapacityReservationBillingRequestsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    capacity_reservation_billing_requests: Optional[list[CapacityReservationBillingRequest]] = Field(
        default=UNSET, alias="CapacityReservationBillingRequests"
    )
    """Information about the request."""


class DescribeCapacityReservationBillingRequestsResultDict(TypedDict):
    next_token: NotRequired[str]
    capacity_reservation_billing_requests: NotRequired[list[CapacityReservationBillingRequestDict]]
