from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_subnet_cidr_block_state import StateSubnetCidrBlockStateOrStr


class SubnetCidrBlockState(SdkBaseModel):
    state: Optional[StateSubnetCidrBlockStateOrStr] = Field(default=UNSET, alias="State")
    """The state of a CIDR block."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A message about the status of the CIDR block, if applicable."""


class SubnetCidrBlockStateDict(TypedDict):
    state: NotRequired[StateSubnetCidrBlockStateOrStr]
    status_message: NotRequired[str]
