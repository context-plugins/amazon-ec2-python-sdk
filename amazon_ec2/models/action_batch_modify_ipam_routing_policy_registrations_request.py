from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionBatchModifyIpamRoutingPolicyRegistrationsRequest(SdkBaseModel):
    action: Literal["BatchModifyIpamRoutingPolicyRegistrations"] = Field(
        default="BatchModifyIpamRoutingPolicyRegistrations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_internet_registry_association_id: str = Field(alias="IpamInternetRegistryAssociationId")
    """The ID of the IPAM internet registry association."""

    delta_json: str = Field(alias="DeltaJson")
    """The batch modifications to apply, in JSON format."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces the batch modification even if individual changes conflict with announced routes. Default: false."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, the operation ignores the request, but does not return an error."""


class ActionBatchModifyIpamRoutingPolicyRegistrationsRequestDict(TypedDict):
    action: Literal["BatchModifyIpamRoutingPolicyRegistrations"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_internet_registry_association_id: str
    delta_json: str
    force: NotRequired[bool]
    client_token: NotRequired[str]
