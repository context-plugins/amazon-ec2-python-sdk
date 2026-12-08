from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateCustomerGatewayRequest(SdkBaseModel):
    action: Literal["CreateCustomerGateway"] = Field(default="CreateCustomerGateway", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    bgp_asn: Optional[int] = Field(default=UNSET, alias="BgpAsn")
    """For customer gateway devices that support BGP, specify the device's ASN. You must specify either BgpAsn or
    BgpAsnExtended when creating the customer gateway. If the ASN is larger than 2,147,483,647, you must use
    BgpAsnExtended. Default: 65000 Valid values: 1 to 2,147,483,647"""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """This member has been deprecated. The Internet-routable IP address for the customer gateway's outside interface.
    The address must be static."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) for the customer gateway certificate."""

    type_: Literal["ipsec.1"] = Field(default="ipsec.1", alias="Type")
    """The type of VPN connection that this customer gateway supports (ipsec.1)."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the customer gateway."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """A name for the customer gateway device. Length Constraints: Up to 255 characters."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The IP address for the customer gateway device's outside interface. The address must be static. If
    OutsideIpAddressType in your VPN connection options is set to PrivateIpv4, you can use an RFC6598 or RFC1918 private
    IPv4 address. If OutsideIpAddressType is set to Ipv6, you can use an IPv6 address."""

    bgp_asn_extended: Optional[int] = Field(default=UNSET, alias="BgpAsnExtended")
    """For customer gateway devices that support BGP, specify the device's ASN. You must specify either BgpAsn or
    BgpAsnExtended when creating the customer gateway. If the ASN is larger than 2,147,483,647, you must use
    BgpAsnExtended. Valid values: 2,147,483,648 to 4,294,967,295"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateCustomerGatewayRequestDict(TypedDict):
    action: Literal["CreateCustomerGateway"]
    version: Literal["2016-11-15"]
    bgp_asn: NotRequired[int]
    public_ip: NotRequired[str]
    certificate_arn: NotRequired[str]
    type_: Literal["ipsec.1"]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    device_name: NotRequired[str]
    ip_address: NotRequired[str]
    bgp_asn_extended: NotRequired[int]
    dry_run: NotRequired[bool]
