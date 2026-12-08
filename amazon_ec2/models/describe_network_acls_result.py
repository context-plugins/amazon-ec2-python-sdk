from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_acl import NetworkAcl, NetworkAclDict


class DescribeNetworkAclsResult(SdkBaseModel):
    network_acls: Optional[list[NetworkAcl]] = Field(default=UNSET, alias="NetworkAcls")
    """Information about the network ACLs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeNetworkAclsResultDict(TypedDict):
    network_acls: NotRequired[list[NetworkAclDict]]
    next_token: NotRequired[str]
