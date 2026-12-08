from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_resource_visibility_settings import (
    ManagedResourceVisibilitySettings,
    ManagedResourceVisibilitySettingsDict,
)


class ModifyManagedResourceVisibilityResult(SdkBaseModel):
    visibility: Optional[ManagedResourceVisibilitySettings] = Field(default=UNSET, alias="Visibility")


class ModifyManagedResourceVisibilityResultDict(TypedDict):
    visibility: NotRequired[ManagedResourceVisibilitySettingsDict]
