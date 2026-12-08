from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubnetConfiguration(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    ipv4: Optional[str] = Field(default=UNSET, alias="Ipv4")
    """The IPv4 address to assign to the endpoint network interface in the subnet. You must provide an IPv4 address if
    the VPC endpoint supports IPv4. If you specify an IPv4 address when modifying a VPC endpoint, we replace the
    existing endpoint network interface with a new endpoint network interface with this IP address. This process
    temporarily disconnects the subnet and the VPC endpoint."""

    ipv6: Optional[str] = Field(default=UNSET, alias="Ipv6")
    """The IPv6 address to assign to the endpoint network interface in the subnet. You must provide an IPv6 address if
    the VPC endpoint supports IPv6. If you specify an IPv6 address when modifying a VPC endpoint, we replace the
    existing endpoint network interface with a new endpoint network interface with this IP address. This process
    temporarily disconnects the subnet and the VPC endpoint."""


class SubnetConfigurationDict(TypedDict):
    subnet_id: NotRequired[str]
    ipv4: NotRequired[str]
    ipv6: NotRequired[str]
