from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateIpamRoutingPolicyRegistrationRequest(SdkBaseModel):
    action: Literal["CreateIpamRoutingPolicyRegistration"] = Field(
        default="CreateIpamRoutingPolicyRegistration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_internet_registry_association_id: str = Field(alias="IpamInternetRegistryAssociationId")
    """The ID of the IPAM internet registry association."""

    cidr: str = Field(alias="Cidr")
    """The IP address prefix in CIDR notation to authorize in the ROA."""

    asns: list[str] = Field(alias="Asns")
    """The Autonomous System Numbers (ASNs) authorized to originate the prefix."""

    permit_more_specific_announcements: Optional[bool] = Field(default=UNSET, alias="PermitMoreSpecificAnnouncements")
    """Specifies whether to permit more specific route announcements than the CIDR prefix. When enabled, ASNs can
    announce sub-prefixes of the authorized CIDR up to the specified maximum length. Default: false."""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The maximum prefix length that the ASNs are authorized to announce. Must be greater than or equal to the prefix
    length of the CIDR. If not specified, defaults to the prefix length of the CIDR (exact match only)."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the routing policy registration."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Forces the creation of the routing policy registration even if it conflicts with an announced route. Default:
    false."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, the operation ignores the request, but does not return an error."""


class ActionCreateIpamRoutingPolicyRegistrationRequestDict(TypedDict):
    action: Literal["CreateIpamRoutingPolicyRegistration"]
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
