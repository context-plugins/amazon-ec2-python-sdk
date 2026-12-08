from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_vpc_encryption_control import AccountVpcEncryptionControl, AccountVpcEncryptionControlDict


class ModifyAccountVpcEncryptionControlResult(SdkBaseModel):
    account_vpc_encryption_control: Optional[AccountVpcEncryptionControl] = Field(
        default=UNSET, alias="AccountVpcEncryptionControl"
    )


class ModifyAccountVpcEncryptionControlResultDict(TypedDict):
    account_vpc_encryption_control: NotRequired[AccountVpcEncryptionControlDict]
