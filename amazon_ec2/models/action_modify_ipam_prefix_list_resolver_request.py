from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_prefix_list_resolver_rule_request import (
    IpamPrefixListResolverRuleRequest,
    IpamPrefixListResolverRuleRequestDict,
)


class ActionModifyIpamPrefixListResolverRequest(SdkBaseModel):
    action: Literal["ModifyIpamPrefixListResolver"] = Field(default="ModifyIpamPrefixListResolver", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_prefix_list_resolver_id: str = Field(alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver to modify."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the IPAM prefix list resolver."""

    rules: Optional[list[IpamPrefixListResolverRuleRequest]] = Field(default=UNSET, alias="Rules")
    """The updated CIDR selection rules for the resolver. These rules replace the existing rules entirely."""


class ActionModifyIpamPrefixListResolverRequestDict(TypedDict):
    action: Literal["ModifyIpamPrefixListResolver"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_prefix_list_resolver_id: str
    description: NotRequired[str]
    rules: NotRequired[list[IpamPrefixListResolverRuleRequestDict]]
