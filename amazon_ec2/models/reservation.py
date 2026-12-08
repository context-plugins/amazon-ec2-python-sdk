from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .instance import Instance, InstanceDict


class Reservation(SdkBaseModel):
    reservation_id: Optional[str] = Field(default=UNSET, alias="ReservationId")
    """The ID of the reservation."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the reservation."""

    requester_id: Optional[str] = Field(default=UNSET, alias="RequesterId")
    """The ID of the requester that launched the instances on your behalf (for example, Amazon Web Services Management
    Console or Auto Scaling)."""

    groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="Groups")
    """Not supported."""

    instances: Optional[list[Instance]] = Field(default=UNSET, alias="Instances")
    """The instances."""


class ReservationDict(TypedDict):
    reservation_id: NotRequired[str]
    owner_id: NotRequired[str]
    requester_id: NotRequired[str]
    groups: NotRequired[list[GroupIdentifierDict]]
    instances: NotRequired[list[InstanceDict]]
