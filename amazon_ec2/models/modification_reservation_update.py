from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ModificationReservationUpdate(SdkBaseModel):
    new_commitment_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NewCommitmentEndDate")
    """The date and time at which the commitment duration will expire after the modification, in the ISO8601 format in
    the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ)."""

    new_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NewStartDate")
    """The start date that the Capacity Reservation will have after the modification, in the ISO8601 format in the UTC
    time zone (YYYY-MM-DDThh:mm:ss.sssZ)."""

    new_commitment_duration: Optional[int] = Field(default=UNSET, alias="NewCommitmentDuration")
    """The commitment duration, in seconds, that the Capacity Reservation will have after the modification."""


class ModificationReservationUpdateDict(TypedDict):
    new_commitment_end_date: NotRequired[RFC3339DateTime]
    new_start_date: NotRequired[RFC3339DateTime]
    new_commitment_duration: NotRequired[int]
