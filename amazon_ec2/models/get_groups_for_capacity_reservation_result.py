from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_group import CapacityReservationGroup, CapacityReservationGroupDict


class GetGroupsForCapacityReservationResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    capacity_reservation_groups: Optional[list[CapacityReservationGroup]] = Field(
        default=UNSET, alias="CapacityReservationGroups"
    )
    """Information about the resource groups to which the Capacity Reservation has been added."""


class GetGroupsForCapacityReservationResultDict(TypedDict):
    next_token: NotRequired[str]
    capacity_reservation_groups: NotRequired[list[CapacityReservationGroupDict]]
