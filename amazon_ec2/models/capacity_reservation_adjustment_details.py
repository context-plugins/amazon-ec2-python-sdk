from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CapacityReservationAdjustmentDetails(SdkBaseModel):
    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The start date that the Capacity Reservation will have after the adjustment."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The end date that the Capacity Reservation will have after the adjustment."""

    commitment_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CommitmentEndDate")
    """The date and time at which the commitment duration will expire after the adjustment."""

    end_date_type: Optional[str] = Field(default=UNSET, alias="EndDateType")
    """Indicates the way in which the Capacity Reservation will end after the adjustment. Possible values are: unlimited
    - The Capacity Reservation remains active until you explicitly cancel it. limited - The Capacity Reservation expires
    automatically at the date and time given by endDate."""

    commitment_duration: Optional[int] = Field(default=UNSET, alias="CommitmentDuration")
    """The commitment duration, in seconds, that the Capacity Reservation will have after the adjustment."""


class CapacityReservationAdjustmentDetailsDict(TypedDict):
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    commitment_end_date: NotRequired[RFC3339DateTime]
    end_date_type: NotRequired[str]
    commitment_duration: NotRequired[int]
