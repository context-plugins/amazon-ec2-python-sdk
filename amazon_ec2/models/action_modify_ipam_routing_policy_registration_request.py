from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyIpamRoutingPolicyRegistrationRequest(SdkBaseModel):
    action: Literal["ModifyIpamRoutingPolicyRegistration"] = Field(
        default="ModifyIpamRoutingPolicyRegistration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_internet_registry_association_id: str = Field(alias="IpamInternetRegistryAssociationId")
    """The ID of the IPAM internet registry association."""

    cidr: str = Field(alias="Cidr")
    """The IP address prefix in CIDR notation identifying the routing policy registration to modify."""

    asns: list[str] = Field(alias="Asns")
    """The updated list of Autonomous System Numbers (ASNs) authorized to originate the prefix."""

    permit_more_specific_announcements: Optional[bool] = Field(default=UNSET, alias="PermitMoreSpecificAnnouncements")
    """Specifies whether to permit more specific route announcements than the CIDR prefix. Default: false."""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The new maximum prefix length that the ASNs are authorized to announce. Must be greater than or equal to the
    prefix length of the CIDR."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description for the routing policy registration."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces the modification even if it conflicts with an announced route. Default: false."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, the operation ignores the request, but does not return an error."""


class ActionModifyIpamRoutingPolicyRegistrationRequestDict(TypedDict):
    action: Literal["ModifyIpamRoutingPolicyRegistration"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_internet_registry_association_id: str
    cidr: str
    asns: list[str]
    permit_more_specific_announcements: NotRequired[bool]
    max_length: NotRequired[int]
    description: NotRequired[str]
    force: NotRequired[bool]
    client_token: NotRequired[str]
