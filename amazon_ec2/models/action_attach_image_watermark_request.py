from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAttachImageWatermarkRequest(SdkBaseModel):
    action: Literal["AttachImageWatermark"] = Field(default="AttachImageWatermark", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    watermark_name: str = Field(alias="WatermarkName")
    """The name for the watermark. Combined with the caller's account ID to form the WatermarkKey
    (accountId:watermarkName). Constraints: 3-128 alphanumeric characters, parentheses (()), square brackets ([]),
    spaces ( ), periods (.), slashes (/), dashes (-), single quotes ('), at-signs (@), or underscores(_)"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAttachImageWatermarkRequestDict(TypedDict):
    action: Literal["AttachImageWatermark"]
    version: Literal["2016-11-15"]
    image_id: str
    watermark_name: str
    dry_run: NotRequired[bool]
