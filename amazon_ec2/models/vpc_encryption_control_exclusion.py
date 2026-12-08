from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_vpc_encryption_control_exclusion import StateVpcEncryptionControlExclusionOrStr


class VpcEncryptionControlExclusion(SdkBaseModel):
    state: Optional[StateVpcEncryptionControlExclusionOrStr] = Field(default=UNSET, alias="State")
    """The current state of the exclusion configuration."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A message providing additional information about the exclusion state."""


class VpcEncryptionControlExclusionDict(TypedDict):
    state: NotRequired[StateVpcEncryptionControlExclusionOrStr]
    state_message: NotRequired[str]
