from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.cancellation_type import CancellationTypeOrStr


class CancellationTerms(SdkBaseModel):
    cancellation_type: Optional[CancellationTypeOrStr] = Field(default=UNSET, alias="CancellationType")
    """The type of cancellation charge. Possible values include commitment-wind-down."""

    reservation_state: Optional[str] = Field(default=UNSET, alias="ReservationState")
    """The state that the Capacity Reservation will transition to after cancellation."""

    committed_instance_count: Optional[int] = Field(default=UNSET, alias="CommittedInstanceCount")
    """The number of instances under commitment after cancellation."""

    charge_commitment_duration_hours: Optional[int] = Field(default=UNSET, alias="ChargeCommitmentDurationHours")
    """The number of hours for which cancellation charges will apply."""

    charge_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ChargeEndDate")
    """The date and time at which cancellation charges will stop."""


class CancellationTermsDict(TypedDict):
    cancellation_type: NotRequired[CancellationTypeOrStr]
    reservation_state: NotRequired[str]
    committed_instance_count: NotRequired[int]
    charge_commitment_duration_hours: NotRequired[int]
    charge_end_date: NotRequired[RFC3339DateTime]
