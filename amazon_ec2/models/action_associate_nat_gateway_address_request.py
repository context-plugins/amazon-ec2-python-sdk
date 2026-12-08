from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateNatGatewayAddressRequest(SdkBaseModel):
    action: Literal["AssociateNatGatewayAddress"] = Field(default="AssociateNatGatewayAddress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """The ID of the NAT gateway."""

    allocation_ids: list[str] = Field(alias="AllocationIds")
    """The allocation IDs of EIPs that you want to associate with your NAT gateway."""

    private_ip_addresses: Optional[list[str]] = Field(default=UNSET, alias="PrivateIpAddresses")
    """The private IPv4 addresses that you want to assign to the NAT gateway."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """For regional NAT gateways only: The Availability Zone where you want to associate an Elastic IP address (EIP).
    The regional NAT gateway uses a separate EIP in each AZ to handle outbound NAT traffic from that AZ. A regional NAT
    gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing
    redundancy, scalability and availability across all the AZs in a Region."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """For regional NAT gateways only: The ID of the Availability Zone where you want to associate an Elastic IP address
    (EIP). The regional NAT gateway uses a separate EIP in each AZ to handle outbound NAT traffic from that AZ. Use this
    instead of AvailabilityZone for consistent identification of AZs across Amazon Web Services Regions. A regional NAT
    gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing
    redundancy, scalability and availability across all the AZs in a Region."""


class ActionAssociateNatGatewayAddressRequestDict(TypedDict):
    action: Literal["AssociateNatGatewayAddress"]
    version: Literal["2016-11-15"]
    nat_gateway_id: str
    allocation_ids: list[str]
    private_ip_addresses: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
