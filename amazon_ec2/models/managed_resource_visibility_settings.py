from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_visibility import DefaultVisibilityOrStr


class ManagedResourceVisibilitySettings(SdkBaseModel):
    default_visibility: Optional[DefaultVisibilityOrStr] = Field(default=UNSET, alias="DefaultVisibility")
    """The default visibility setting for managed resources. A value of hidden indicates that managed resources are not
    included in Describe operation responses by default. A value of visible indicates that managed resources are
    included by default."""


class ManagedResourceVisibilitySettingsDict(TypedDict):
    default_visibility: NotRequired[DefaultVisibilityOrStr]
