from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachImageWatermarkRequest(SdkBaseModel):
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    watermark_key: str = Field(alias="WatermarkKey")
    """The watermark key to remove, in accountId:watermarkName format (for example, 123456789012:approvedAmi)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DetachImageWatermarkRequestDict(TypedDict):
    image_id: str
    watermark_key: str
    dry_run: NotRequired[bool]
