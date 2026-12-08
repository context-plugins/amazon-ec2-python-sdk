from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachImageWatermarkResult(SdkBaseModel):
    watermark_key: Optional[str] = Field(default=UNSET, alias="WatermarkKey")
    """The watermark identifier, in accountId:watermarkName format (for example, 123456789012:approvedAmi)."""


class AttachImageWatermarkResultDict(TypedDict):
    watermark_key: NotRequired[str]
