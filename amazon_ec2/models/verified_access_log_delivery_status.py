from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_verified_access_log_delivery_status import CodeVerifiedAccessLogDeliveryStatusOrStr


class VerifiedAccessLogDeliveryStatus(SdkBaseModel):
    code: Optional[CodeVerifiedAccessLogDeliveryStatusOrStr] = Field(default=UNSET, alias="Code")
    """The status code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The status message."""


class VerifiedAccessLogDeliveryStatusDict(TypedDict):
    code: NotRequired[CodeVerifiedAccessLogDeliveryStatusOrStr]
    message: NotRequired[str]
