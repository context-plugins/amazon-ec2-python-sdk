from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allowed_images_settings_state import AllowedImagesSettingsStateOrStr


class DisableAllowedImagesSettingsResult(SdkBaseModel):
    allowed_images_settings_state: Optional[AllowedImagesSettingsStateOrStr] = Field(
        default=UNSET, alias="AllowedImagesSettingsState"
    )
    """Returns disabled if the request succeeds; otherwise, it returns an error."""


class DisableAllowedImagesSettingsResultDict(TypedDict):
    allowed_images_settings_state: NotRequired[AllowedImagesSettingsStateOrStr]
