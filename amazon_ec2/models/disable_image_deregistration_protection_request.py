from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableImageDeregistrationProtectionRequest(SdkBaseModel):
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisableImageDeregistrationProtectionRequestDict(TypedDict):
    image_id: str
    dry_run: NotRequired[bool]
