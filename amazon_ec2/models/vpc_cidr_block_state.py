from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_vpc_cidr_block_state import StateVpcCidrBlockStateOrStr


class VpcCidrBlockState(SdkBaseModel):
    state: Optional[StateVpcCidrBlockStateOrStr] = Field(default=UNSET, alias="State")
    """The state of the CIDR block."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A message about the status of the CIDR block, if applicable."""


class VpcCidrBlockStateDict(TypedDict):
    state: NotRequired[StateVpcCidrBlockStateOrStr]
    status_message: NotRequired[str]
