from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group import GroupOrStr


class LoadPermissionRequest(SdkBaseModel):
    group: Optional[GroupOrStr] = Field(default=UNSET, alias="Group")
    """The name of the group."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The Amazon Web Services account ID."""


class LoadPermissionRequestDict(TypedDict):
    group: NotRequired[GroupOrStr]
    user_id: NotRequired[str]
