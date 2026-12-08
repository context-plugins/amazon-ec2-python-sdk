from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CapacityReservationCommitmentInfo(SdkBaseModel):
    committed_instance_count: Optional[int] = Field(default=UNSET, alias="CommittedInstanceCount")
    """The instance capacity that you committed to when you requested the future-dated Capacity Reservation."""

    commitment_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CommitmentEndDate")
    """The date and time at which the commitment duration expires, in the ISO8601 format in the UTC time zone
    (YYYY-MM-DDThh:mm:ss.sssZ). You can't decrease the instance count or cancel the Capacity Reservation before this
    date and time."""

    commitment_duration: Optional[int] = Field(default=UNSET, alias="CommitmentDuration")
    """The commitment duration, in seconds, for the future-dated Capacity Reservation. This is the minimum duration for
    which you commit to having the Capacity Reservation in the active state in your account after it has been
    delivered."""


class CapacityReservationCommitmentInfoDict(TypedDict):
    committed_instance_count: NotRequired[int]
    commitment_end_date: NotRequired[RFC3339DateTime]
    commitment_duration: NotRequired[int]
