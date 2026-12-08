from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableImageDeregistrationProtectionRequest(SdkBaseModel):
    action: Literal["EnableImageDeregistrationProtection"] = Field(
        default="EnableImageDeregistrationProtection", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    with_cooldown: Optional[bool] = Field(default=UNSET, alias="WithCooldown")
    """If true, enforces deregistration protection for 24 hours after deregistration protection is disabled."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableImageDeregistrationProtectionRequestDict(TypedDict):
    action: Literal["EnableImageDeregistrationProtection"]
    version: Literal["2016-11-15"]
    image_id: str
    with_cooldown: NotRequired[bool]
    dry_run: NotRequired[bool]
