from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cidr_authorization_context import CidrAuthorizationContext, CidrAuthorizationContextDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionProvisionByoipCidrRequest(SdkBaseModel):
    action: Literal["ProvisionByoipCidr"] = Field(default="ProvisionByoipCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr: str = Field(alias="Cidr")
    """The public IPv4 or IPv6 address range, in CIDR notation. The most specific IPv4 prefix that you can specify is
    /24. The most specific IPv6 address range that you can bring is /48 for CIDRs that are publicly advertisable and /56
    for CIDRs that are not publicly advertisable. The address range cannot overlap with another address range that
    you've brought to this or another Region."""

    cidr_authorization_context: Optional[CidrAuthorizationContext] = Field(
        default=UNSET, alias="CidrAuthorizationContext"
    )
    publicly_advertisable: Optional[bool] = Field(default=UNSET, alias="PubliclyAdvertisable")
    """(IPv6 only) Indicate whether the address range will be publicly advertised to the internet. Default: true"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the address range and the address pool."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    pool_tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="PoolTagSpecifications")
    """The tags to apply to the address pool."""

    multi_region: Optional[bool] = Field(default=UNSET, alias="MultiRegion")
    """Reserved."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """If you have Local Zones enabled, you can choose a network border group for Local Zones when you provision and
    advertise a BYOIPv4 CIDR. Choose the network border group carefully as the EIP and the Amazon Web Services resource
    it is associated with must reside in the same network border group. You can provision BYOIP address ranges to and
    advertise them in the following Local Zone network border groups: us-east-1-dfw-2 us-west-2-lax-1 us-west-2-phx-2
    You cannot provision or advertise BYOIPv6 address ranges in Local Zones at this time."""


class ActionProvisionByoipCidrRequestDict(TypedDict):
    action: Literal["ProvisionByoipCidr"]
    version: Literal["2016-11-15"]
    cidr: str
    cidr_authorization_context: NotRequired[CidrAuthorizationContextDict]
    publicly_advertisable: NotRequired[bool]
    description: NotRequired[str]
    dry_run: NotRequired[bool]
    pool_tag_specifications: NotRequired[list[TagSpecificationDict]]
    multi_region: NotRequired[bool]
    network_border_group: NotRequired[str]
