from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_capacity_block import StateCapacityBlockOrStr
from .tag_model import TagModel, TagModelDict


class CapacityBlock(SdkBaseModel):
    capacity_block_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockId")
    """The ID of the Capacity Block."""

    ultraserver_type: Optional[str] = Field(default=UNSET, alias="UltraserverType")
    """The EC2 UltraServer type of the Capacity Block."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the Capacity Block."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID of the Capacity Block."""

    capacity_reservation_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityReservationIds")
    """The ID of the Capacity Reservation."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The date and time at which the Capacity Block was started."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time at which the Capacity Block expires. When a Capacity Block expires, all instances in the
    Capacity Block are terminated."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time at which the Capacity Block was created."""

    state: Optional[StateCapacityBlockOrStr] = Field(default=UNSET, alias="State")
    """The state of the Capacity Block."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the Capacity Block."""


class CapacityBlockDict(TypedDict):
    capacity_block_id: NotRequired[str]
    ultraserver_type: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    capacity_reservation_ids: NotRequired[list[str]]
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    create_date: NotRequired[RFC3339DateTime]
    state: NotRequired[StateCapacityBlockOrStr]
    tags: NotRequired[list[TagModelDict]]
