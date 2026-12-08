from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation import CapacityReservation, CapacityReservationDict


class CreateCapacityReservationBySplittingResult(SdkBaseModel):
    source_capacity_reservation: Optional[CapacityReservation] = Field(default=UNSET, alias="SourceCapacityReservation")
    destination_capacity_reservation: Optional[CapacityReservation] = Field(
        default=UNSET, alias="DestinationCapacityReservation"
    )
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances in the new Capacity Reservation. The number of instances in the source Capacity
    Reservation was reduced by this amount."""


class CreateCapacityReservationBySplittingResultDict(TypedDict):
    source_capacity_reservation: NotRequired[CapacityReservationDict]
    destination_capacity_reservation: NotRequired[CapacityReservationDict]
    instance_count: NotRequired[int]
