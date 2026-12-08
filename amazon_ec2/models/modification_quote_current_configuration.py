from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ModificationQuoteCurrentConfiguration(SdkBaseModel):
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances in the Capacity Reservation."""

    reservation_state: Optional[str] = Field(default=UNSET, alias="ReservationState")
    """The current state of the Capacity Reservation."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The start date that the Capacity Reservation has before the quoted modification is applied."""

    original_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OriginalStartDate")
    """The start date that the Capacity Reservation was originally requested with. This value does not change when you
    push out the start date."""


class ModificationQuoteCurrentConfigurationDict(TypedDict):
    instance_count: NotRequired[int]
    reservation_state: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    original_start_date: NotRequired[RFC3339DateTime]
