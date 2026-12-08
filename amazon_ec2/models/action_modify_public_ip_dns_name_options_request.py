from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.hostname_type_publicdualstackdnsname import HostnameTypePublicdualstackdnsnameOrStr


class ActionModifyPublicIpDnsNameOptionsRequest(SdkBaseModel):
    action: Literal["ModifyPublicIpDnsNameOptions"] = Field(default="ModifyPublicIpDnsNameOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """A network interface ID."""

    hostname_type: HostnameTypePublicdualstackdnsnameOrStr = Field(alias="HostnameType")
    """The public hostname type. For more information, see EC2 instance hostnames, DNS names, and domains in the Amazon
    EC2 User Guide. public-dual-stack-dns-name: A dual-stack public hostname for a network interface. Requests from
    within the VPC resolve to both the private IPv4 address and the IPv6 Global Unicast Address of the network
    interface. Requests from the internet resolve to both the public IPv4 and the IPv6 GUA address of the network
    interface. public-ipv4-dns-name: An IPv4-enabled public hostname for a network interface. Requests from within the
    VPC resolve to the private primary IPv4 add"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyPublicIpDnsNameOptionsRequestDict(TypedDict):
    action: Literal["ModifyPublicIpDnsNameOptions"]
    version: Literal["2016-11-15"]
    network_interface_id: str
    hostname_type: HostnameTypePublicdualstackdnsnameOrStr
    dry_run: NotRequired[bool]
