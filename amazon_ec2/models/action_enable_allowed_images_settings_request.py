from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_images_settings_state_enabled import AllowedImagesSettingsStateEnabledOrStr


class ActionEnableAllowedImagesSettingsRequest(SdkBaseModel):
    action: Literal["EnableAllowedImagesSettings"] = Field(default="EnableAllowedImagesSettings", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    allowed_images_settings_state: AllowedImagesSettingsStateEnabledOrStr = Field(alias="AllowedImagesSettingsState")
    """Specify enabled to apply the image criteria specified by the Allowed AMIs settings. Specify audit-mode so that
    you can check which AMIs will be allowed or not allowed by the image criteria."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableAllowedImagesSettingsRequestDict(TypedDict):
    action: Literal["EnableAllowedImagesSettings"]
    version: Literal["2016-11-15"]
    allowed_images_settings_state: AllowedImagesSettingsStateEnabledOrStr
    dry_run: NotRequired[bool]
