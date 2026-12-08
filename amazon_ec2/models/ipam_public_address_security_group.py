from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamPublicAddressSecurityGroup(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The security group's name."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The security group's ID."""


class IpamPublicAddressSecurityGroupDict(TypedDict):
    group_name: NotRequired[str]
    group_id: NotRequired[str]
