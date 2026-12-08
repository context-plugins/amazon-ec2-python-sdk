from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroupIdentifier(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the security group."""


class SecurityGroupIdentifierDict(TypedDict):
    group_id: NotRequired[str]
    group_name: NotRequired[str]
