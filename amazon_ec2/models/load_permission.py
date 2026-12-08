from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group import GroupOrStr


class LoadPermission(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The Amazon Web Services account ID."""

    group: Optional[GroupOrStr] = Field(default=UNSET, alias="Group")
    """The name of the group."""


class LoadPermissionDict(TypedDict):
    user_id: NotRequired[str]
    group: NotRequired[GroupOrStr]
