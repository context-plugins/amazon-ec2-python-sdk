from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableFastLaunchRequest(SdkBaseModel):
    image_id: str = Field(alias="ImageId")
    """Specify the ID of the image for which to disable Windows fast launch."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces the image settings to turn off Windows fast launch for your Windows AMI. This parameter overrides any
    errors that are encountered while cleaning up resources in your account."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisableFastLaunchRequestDict(TypedDict):
    image_id: str
    force: NotRequired[bool]
    dry_run: NotRequired[bool]
