from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateVpnGatewayRequest(SdkBaseModel):
    action: Literal["CreateVpnGateway"] = Field(default="CreateVpnGateway", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the virtual private gateway."""

    type_: Literal["ipsec.1"] = Field(default="ipsec.1", alias="Type")
    """The type of VPN connection this virtual private gateway supports."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the virtual private gateway."""

    amazon_side_asn: Optional[int] = Field(default=UNSET, alias="AmazonSideAsn")
    """A private Autonomous System Number (ASN) for the Amazon side of a BGP session. If you're using a 16-bit ASN, it
    must be in the 64512 to 65534 range. If you're using a 32-bit ASN, it must be in the 4200000000 to 4294967294 range.
    Default: 64512"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateVpnGatewayRequestDict(TypedDict):
    action: Literal["CreateVpnGateway"]
    version: Literal["2016-11-15"]
    availability_zone: NotRequired[str]
    type_: Literal["ipsec.1"]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    amazon_side_asn: NotRequired[int]
    dry_run: NotRequired[bool]
