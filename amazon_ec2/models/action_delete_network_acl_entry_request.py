from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteNetworkAclEntryRequest(SdkBaseModel):
    action: Literal["DeleteNetworkAclEntry"] = Field(default="DeleteNetworkAclEntry", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_acl_id: str = Field(alias="NetworkAclId")
    """The ID of the network ACL."""

    rule_number: int = Field(alias="RuleNumber")
    """The rule number of the entry to delete."""

    egress: bool = Field(alias="Egress")
    """Indicates whether the rule is an egress rule."""


class ActionDeleteNetworkAclEntryRequestDict(TypedDict):
    action: Literal["DeleteNetworkAclEntry"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    network_acl_id: str
    rule_number: int
    egress: bool
