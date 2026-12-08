from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImageWatermark(SdkBaseModel):
    watermark_key: Optional[str] = Field(default=UNSET, alias="WatermarkKey")
    """The watermark identifier, in accountId:watermarkName format (for example, 123456789012:approvedAmi). The
    accountId portion is the Amazon Web Services account ID of the watermark creator. The watermarkName portion is
    customer-provided."""

    source_image_region: Optional[str] = Field(default=UNSET, alias="SourceImageRegion")
    """The Region where the watermark was originally attached."""

    source_image_id: Optional[str] = Field(default=UNSET, alias="SourceImageId")
    """The ID of the AMI to which the watermark was originally attached."""

    source_image_creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SourceImageCreationTime")
    """The creation date of the source AMI, in the following format: YYYY-MM-DDTHH:MM:SS.ssssss+HH:MM."""

    watermark_creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="WatermarkCreationTime")
    """The date and time the watermark was attached to the AMI, in the following format:
    YYYY-MM-DDTHH:MM:SS.ssssss+HH:MM."""


class ImageWatermarkDict(TypedDict):
    watermark_key: NotRequired[str]
    source_image_region: NotRequired[str]
    source_image_id: NotRequired[str]
    source_image_creation_time: NotRequired[RFC3339DateTime]
    watermark_creation_time: NotRequired[RFC3339DateTime]
