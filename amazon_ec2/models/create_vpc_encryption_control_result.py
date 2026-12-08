from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_encryption_control import VpcEncryptionControl, VpcEncryptionControlDict


class CreateVpcEncryptionControlResult(SdkBaseModel):
    vpc_encryption_control: Optional[VpcEncryptionControl] = Field(default=UNSET, alias="VpcEncryptionControl")


class CreateVpcEncryptionControlResultDict(TypedDict):
    vpc_encryption_control: NotRequired[VpcEncryptionControlDict]
