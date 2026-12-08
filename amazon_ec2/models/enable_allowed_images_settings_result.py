from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_images_settings_state_enable_allowed_images_settings_result import (
    AllowedImagesSettingsStateEnableAllowedImagesSettingsResultOrStr,
)


class EnableAllowedImagesSettingsResult(SdkBaseModel):
    allowed_images_settings_state: Optional[AllowedImagesSettingsStateEnableAllowedImagesSettingsResultOrStr] = Field(
        default=UNSET, alias="AllowedImagesSettingsState"
    )
    """Returns enabled or audit-mode if the request succeeds; otherwise, it returns an error."""


class EnableAllowedImagesSettingsResultDict(TypedDict):
    allowed_images_settings_state: NotRequired[AllowedImagesSettingsStateEnableAllowedImagesSettingsResultOrStr]
