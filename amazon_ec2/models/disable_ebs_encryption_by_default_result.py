from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableEbsEncryptionByDefaultResult(SdkBaseModel):
    ebs_encryption_by_default: Optional[bool] = Field(default=UNSET, alias="EbsEncryptionByDefault")
    """The updated status of encryption by default."""


class DisableEbsEncryptionByDefaultResultDict(TypedDict):
    ebs_encryption_by_default: NotRequired[bool]
