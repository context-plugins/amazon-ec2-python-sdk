from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reservation_type_subnet_cidr_reservation import ReservationTypeSubnetCidrReservationOrStr
from .tag_model import TagModel, TagModelDict


class SubnetCidrReservation(SdkBaseModel):
    subnet_cidr_reservation_id: Optional[str] = Field(default=UNSET, alias="SubnetCidrReservationId")
    """The ID of the subnet CIDR reservation."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR that has been reserved."""

    reservation_type: Optional[ReservationTypeSubnetCidrReservationOrStr] = Field(
        default=UNSET, alias="ReservationType"
    )
    """The type of reservation."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the account that owns the subnet CIDR reservation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description assigned to the subnet CIDR reservation."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the subnet CIDR reservation."""


class SubnetCidrReservationDict(TypedDict):
    subnet_cidr_reservation_id: NotRequired[str]
    subnet_id: NotRequired[str]
    cidr: NotRequired[str]
    reservation_type: NotRequired[ReservationTypeSubnetCidrReservationOrStr]
    owner_id: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
