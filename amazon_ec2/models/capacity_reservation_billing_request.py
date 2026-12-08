from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_reservation_info import CapacityReservationInfo, CapacityReservationInfoDict
from .enums.status_capacity_reservation_billing_request import StatusCapacityReservationBillingRequestOrStr


class CapacityReservationBillingRequest(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    requested_by: Optional[str] = Field(default=UNSET, alias="RequestedBy")
    """The ID of the Amazon Web Services account that initiated the request."""

    unused_reservation_billing_owner_id: Optional[str] = Field(default=UNSET, alias="UnusedReservationBillingOwnerId")
    """The ID of the Amazon Web Services account to which the request was sent."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTime")
    """The date and time, in UTC time format, at which the request was initiated."""

    status: Optional[StatusCapacityReservationBillingRequestOrStr] = Field(default=UNSET, alias="Status")
    """The status of the request. For more information, see View billing assignment requests for a shared Amazon EC2
    Capacity Reservation."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """Information about the status."""

    capacity_reservation_info: Optional[CapacityReservationInfo] = Field(default=UNSET, alias="CapacityReservationInfo")


class CapacityReservationBillingRequestDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    requested_by: NotRequired[str]
    unused_reservation_billing_owner_id: NotRequired[str]
    last_update_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusCapacityReservationBillingRequestOrStr]
    status_message: NotRequired[str]
    capacity_reservation_info: NotRequired[CapacityReservationInfoDict]
