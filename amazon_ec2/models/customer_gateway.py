from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CustomerGateway(SdkBaseModel):
    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) for the customer gateway certificate."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The name of customer gateway device."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the customer gateway."""

    bgp_asn_extended: Optional[str] = Field(default=UNSET, alias="BgpAsnExtended")
    """The customer gateway device's Border Gateway Protocol (BGP) Autonomous System Number (ASN). Valid values:
    2,147,483,648 to 4,294,967,295"""

    customer_gateway_id: Optional[str] = Field(default=UNSET, alias="CustomerGatewayId")
    """The ID of the customer gateway."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the customer gateway (pending | available | deleting | deleted)."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of VPN connection the customer gateway supports (ipsec.1)."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address for the customer gateway device's outside interface. The address must be static. If
    OutsideIpAddressType in your VPN connection options is set to PrivateIpv4, you can use an RFC6598 or RFC1918 private
    IPv4 address. If OutsideIpAddressType is set to PublicIpv4, you can use a public IPv4 address. If
    OutsideIpAddressType is set to Ipv6, you can use a public IPv6 address."""

    bgp_asn: Optional[str] = Field(default=UNSET, alias="BgpAsn")
    """The customer gateway device's Border Gateway Protocol (BGP) Autonomous System Number (ASN). Valid values: 1 to
    2,147,483,647"""


class CustomerGatewayDict(TypedDict):
    certificate_arn: NotRequired[str]
    device_name: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    bgp_asn_extended: NotRequired[str]
    customer_gateway_id: NotRequired[str]
    state: NotRequired[str]
    type_: NotRequired[str]
    ip_address: NotRequired[str]
    bgp_asn: NotRequired[str]
