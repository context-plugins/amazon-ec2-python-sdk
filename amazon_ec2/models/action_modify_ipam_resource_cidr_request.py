from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyIpamResourceCidrRequest(SdkBaseModel):
    action: Literal["ModifyIpamResourceCidr"] = Field(default="ModifyIpamResourceCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource you want to modify."""

    resource_cidr: str = Field(alias="ResourceCidr")
    """The CIDR of the resource you want to modify."""

    resource_region: str = Field(alias="ResourceRegion")
    """The Amazon Web Services Region of the resource you want to modify."""

    current_ipam_scope_id: str = Field(alias="CurrentIpamScopeId")
    """The ID of the current scope that the resource CIDR is in."""

    destination_ipam_scope_id: Optional[str] = Field(default=UNSET, alias="DestinationIpamScopeId")
    """The ID of the scope you want to transfer the resource CIDR to."""

    monitored: bool = Field(alias="Monitored")
    """Determines if the resource is monitored by IPAM. If a resource is monitored, the resource is discovered by IPAM
    and you can view details about the resource’s CIDR."""


class ActionModifyIpamResourceCidrRequestDict(TypedDict):
    action: Literal["ModifyIpamResourceCidr"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    resource_id: str
    resource_cidr: str
    resource_region: str
    current_ipam_scope_id: str
    destination_ipam_scope_id: NotRequired[str]
    monitored: bool
