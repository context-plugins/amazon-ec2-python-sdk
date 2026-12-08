from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation import CapacityReservation, CapacityReservationDict


class CreateCapacityReservationResult(SdkBaseModel):
    capacity_reservation: Optional[CapacityReservation] = Field(default=UNSET, alias="CapacityReservation")


class CreateCapacityReservationResultDict(TypedDict):
    capacity_reservation: NotRequired[CapacityReservationDict]
