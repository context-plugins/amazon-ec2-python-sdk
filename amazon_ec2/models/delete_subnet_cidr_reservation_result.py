from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet_cidr_reservation import SubnetCidrReservation, SubnetCidrReservationDict


class DeleteSubnetCidrReservationResult(SdkBaseModel):
    deleted_subnet_cidr_reservation: Optional[SubnetCidrReservation] = Field(
        default=UNSET, alias="DeletedSubnetCidrReservation"
    )


class DeleteSubnetCidrReservationResultDict(TypedDict):
    deleted_subnet_cidr_reservation: NotRequired[SubnetCidrReservationDict]
