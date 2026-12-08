from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_encryption_control import VpcEncryptionControl, VpcEncryptionControlDict


class DescribeVpcEncryptionControlsResult(SdkBaseModel):
    vpc_encryption_controls: Optional[list[VpcEncryptionControl]] = Field(default=UNSET, alias="VpcEncryptionControls")
    """Information about the VPC Encryption Control configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeVpcEncryptionControlsResultDict(TypedDict):
    vpc_encryption_controls: NotRequired[list[VpcEncryptionControlDict]]
    next_token: NotRequired[str]
