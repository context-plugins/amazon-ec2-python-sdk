from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApplySecurityGroupsToClientVpnTargetNetworkResult(SdkBaseModel):
    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the applied security groups."""


class ApplySecurityGroupsToClientVpnTargetNetworkResultDict(TypedDict):
    security_group_ids: NotRequired[list[str]]
