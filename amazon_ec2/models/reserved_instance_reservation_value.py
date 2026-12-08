from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reservation_value import ReservationValue, ReservationValueDict


class ReservedInstanceReservationValue(SdkBaseModel):
    reservation_value: Optional[ReservationValue] = Field(default=UNSET, alias="ReservationValue")
    reserved_instance_id: Optional[str] = Field(default=UNSET, alias="ReservedInstanceId")
    """The ID of the Convertible Reserved Instance that you are exchanging."""


class ReservedInstanceReservationValueDict(TypedDict):
    reservation_value: NotRequired[ReservationValueDict]
    reserved_instance_id: NotRequired[str]
