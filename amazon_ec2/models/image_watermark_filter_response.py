from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageWatermarkFilterResponse(SdkBaseModel):
    watermark_key: Optional[str] = Field(default=UNSET, alias="WatermarkKey")
    """The accountId:name of the watermark. Supports wildcards (*, ?)."""

    source_image_region: Optional[str] = Field(default=UNSET, alias="SourceImageRegion")
    """The Region where the watermark was originally created. Supports wildcards (*, ?)."""

    maximum_days_since_source_image_created: Optional[int] = Field(
        default=UNSET, alias="MaximumDaysSinceSourceImageCreated"
    )
    """The maximum number of days that have elapsed since the source image was created. Constraints: Minimum value of 0.
    Maximum value of 2147483647."""

    maximum_days_since_watermark_created: Optional[int] = Field(default=UNSET, alias="MaximumDaysSinceWatermarkCreated")
    """The maximum number of days that have elapsed since the watermark was attached to the image. Constraints: Minimum
    value of 0. Maximum value of 2147483647."""


class ImageWatermarkFilterResponseDict(TypedDict):
    watermark_key: NotRequired[str]
    source_image_region: NotRequired[str]
    maximum_days_since_source_image_created: NotRequired[int]
    maximum_days_since_watermark_created: NotRequired[int]
