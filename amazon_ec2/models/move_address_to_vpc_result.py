from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_move_address_to_vpc_result import StatusMoveAddressToVpcResultOrStr


class MoveAddressToVpcResult(SdkBaseModel):
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The allocation ID for the Elastic IP address."""

    status: Optional[StatusMoveAddressToVpcResultOrStr] = Field(default=UNSET, alias="Status")
    """The status of the move of the IP address."""


class MoveAddressToVpcResultDict(TypedDict):
    allocation_id: NotRequired[str]
    status: NotRequired[StatusMoveAddressToVpcResultOrStr]
