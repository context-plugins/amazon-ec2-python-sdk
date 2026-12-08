from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_scope import IpamScope, IpamScopeDict


class DescribeIpamScopesResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipam_scopes: Optional[list[IpamScope]] = Field(default=UNSET, alias="IpamScopes")
    """The scopes you want information on."""


class DescribeIpamScopesResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_scopes: NotRequired[list[IpamScopeDict]]
