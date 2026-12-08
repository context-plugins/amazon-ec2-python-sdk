from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyEbsDefaultKmsKeyIdResult(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The Amazon Resource Name (ARN) of the default KMS key for encryption by default."""


class ModifyEbsDefaultKmsKeyIdResultDict(TypedDict):
    kms_key_id: NotRequired[str]
