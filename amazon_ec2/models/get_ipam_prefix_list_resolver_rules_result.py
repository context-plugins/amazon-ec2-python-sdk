from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver_rule import IpamPrefixListResolverRule, IpamPrefixListResolverRuleDict


class GetIpamPrefixListResolverRulesResult(SdkBaseModel):
    rules: Optional[list[IpamPrefixListResolverRule]] = Field(default=UNSET, alias="Rules")
    """The CIDR selection rules for the IPAM prefix list resolver."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetIpamPrefixListResolverRulesResultDict(TypedDict):
    rules: NotRequired[list[IpamPrefixListResolverRuleDict]]
    next_token: NotRequired[str]
