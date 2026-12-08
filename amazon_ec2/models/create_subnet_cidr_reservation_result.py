from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet_cidr_reservation import SubnetCidrReservation, SubnetCidrReservationDict


class CreateSubnetCidrReservationResult(SdkBaseModel):
    subnet_cidr_reservation: Optional[SubnetCidrReservation] = Field(default=UNSET, alias="SubnetCidrReservation")


class CreateSubnetCidrReservationResultDict(TypedDict):
    subnet_cidr_reservation: NotRequired[SubnetCidrReservationDict]
