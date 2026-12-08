from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reservation_value import ReservationValue, ReservationValueDict
from .target_configuration import TargetConfiguration, TargetConfigurationDict


class TargetReservationValue(SdkBaseModel):
    reservation_value: Optional[ReservationValue] = Field(default=UNSET, alias="ReservationValue")
    target_configuration: Optional[TargetConfiguration] = Field(default=UNSET, alias="TargetConfiguration")


class TargetReservationValueDict(TypedDict):
    reservation_value: NotRequired[ReservationValueDict]
    target_configuration: NotRequired[TargetConfigurationDict]
