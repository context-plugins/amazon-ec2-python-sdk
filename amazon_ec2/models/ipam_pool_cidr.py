from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_ipam_pool_cidr import StateIpamPoolCidrOrStr
from .ipam_pool_cidr_failure_reason import IpamPoolCidrFailureReason, IpamPoolCidrFailureReasonDict


class IpamPoolCidr(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR provisioned to the IPAM pool. A CIDR is a representation of an IP address and its associated network
    mask (or netmask) and refers to a range of IP addresses. An IPv4 CIDR example is 10.24.34.0/23. An IPv6 CIDR example
    is 2001:DB8::/32."""

    state: Optional[StateIpamPoolCidrOrStr] = Field(default=UNSET, alias="State")
    """The state of the CIDR."""

    failure_reason: Optional[IpamPoolCidrFailureReason] = Field(default=UNSET, alias="FailureReason")
    ipam_pool_cidr_id: Optional[str] = Field(default=UNSET, alias="IpamPoolCidrId")
    """The IPAM pool CIDR ID."""

    netmask_length: Optional[int] = Field(default=UNSET, alias="NetmaskLength")
    """The netmask length of the CIDR you'd like to provision to a pool. Can be used for provisioning Amazon-provided
    IPv6 CIDRs to top-level pools and for provisioning CIDRs to pools with source pools. Cannot be used to provision
    BYOIP CIDRs to top-level pools. "NetmaskLength" or "Cidr" is required."""


class IpamPoolCidrDict(TypedDict):
    cidr: NotRequired[str]
    state: NotRequired[StateIpamPoolCidrOrStr]
    failure_reason: NotRequired[IpamPoolCidrFailureReasonDict]
    ipam_pool_cidr_id: NotRequired[str]
    netmask_length: NotRequired[int]
