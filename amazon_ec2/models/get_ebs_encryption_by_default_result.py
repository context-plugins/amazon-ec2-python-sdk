from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sse_type import SseTypeOrStr


class GetEbsEncryptionByDefaultResult(SdkBaseModel):
    ebs_encryption_by_default: Optional[bool] = Field(default=UNSET, alias="EbsEncryptionByDefault")
    """Indicates whether encryption by default is enabled."""

    sse_type: Optional[SseTypeOrStr] = Field(default=UNSET, alias="SseType")
    """Reserved for future use."""


class GetEbsEncryptionByDefaultResultDict(TypedDict):
    ebs_encryption_by_default: NotRequired[bool]
    sse_type: NotRequired[SseTypeOrStr]
