from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_vpc_encryption_control import ModeVpcEncryptionControlOrStr
from .enums.state_vpc_encryption_control import StateVpcEncryptionControlOrStr
from .tag_model import TagModel, TagModelDict
from .vpc_encryption_control_exclusions import VpcEncryptionControlExclusions, VpcEncryptionControlExclusionsDict


class VpcEncryptionControl(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC associated with the encryption control configuration."""

    vpc_encryption_control_id: Optional[str] = Field(default=UNSET, alias="VpcEncryptionControlId")
    """The ID of the VPC Encryption Control configuration."""

    mode: Optional[ModeVpcEncryptionControlOrStr] = Field(default=UNSET, alias="Mode")
    """The encryption mode for the VPC Encryption Control configuration."""

    state: Optional[StateVpcEncryptionControlOrStr] = Field(default=UNSET, alias="State")
    """The current state of the VPC Encryption Control configuration."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A message providing additional information about the encryption control state."""

    resource_exclusions: Optional[VpcEncryptionControlExclusions] = Field(default=UNSET, alias="ResourceExclusions")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the VPC Encryption Control configuration."""


class VpcEncryptionControlDict(TypedDict):
    vpc_id: NotRequired[str]
    vpc_encryption_control_id: NotRequired[str]
    mode: NotRequired[ModeVpcEncryptionControlOrStr]
    state: NotRequired[StateVpcEncryptionControlOrStr]
    state_message: NotRequired[str]
    resource_exclusions: NotRequired[VpcEncryptionControlExclusionsDict]
    tags: NotRequired[list[TagModelDict]]
