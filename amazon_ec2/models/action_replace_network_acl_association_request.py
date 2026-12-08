from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionReplaceNetworkAclAssociationRequest(SdkBaseModel):
    action: Literal["ReplaceNetworkAclAssociation"] = Field(default="ReplaceNetworkAclAssociation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    association_id: str = Field(alias="AssociationId")
    """The ID of the current association between the original network ACL and the subnet."""

    network_acl_id: str = Field(alias="NetworkAclId")
    """The ID of the new network ACL to associate with the subnet."""


class ActionReplaceNetworkAclAssociationRequestDict(TypedDict):
    action: Literal["ReplaceNetworkAclAssociation"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    association_id: str
    network_acl_id: str
