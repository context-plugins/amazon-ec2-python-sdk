from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.move_status import MoveStatusOrStr


class MovingAddressStatus(SdkBaseModel):
    move_status: Optional[MoveStatusOrStr] = Field(default=UNSET, alias="MoveStatus")
    """The status of the Elastic IP address that's being moved or restored."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The Elastic IP address."""


class MovingAddressStatusDict(TypedDict):
    move_status: NotRequired[MoveStatusOrStr]
    public_ip: NotRequired[str]
