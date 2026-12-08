from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AvailabilityZoneAddress(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """For regional NAT gateways only: The Availability Zone where this specific NAT gateway configuration will be
    active. Each AZ in a regional NAT gateway has its own configuration to handle outbound NAT traffic from that AZ. A
    regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC,
    providing redundancy, scalability and availability across all the AZs in a Region."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """For regional NAT gateways only: The ID of the Availability Zone where this specific NAT gateway configuration
    will be active. Each AZ in a regional NAT gateway has its own configuration to handle outbound NAT traffic from that
    AZ. Use this instead of AvailabilityZone for consistent identification of AZs across Amazon Web Services Regions. A
    regional NAT gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC,
    providing redundancy, scalability and availability across all the AZs in a Region."""

    allocation_ids: Optional[list[str]] = Field(default=UNSET, alias="AllocationIds")
    """The allocation IDs of the Elastic IP addresses (EIPs) to be used for handling outbound NAT traffic in this
    specific Availability Zone."""


class AvailabilityZoneAddressDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    allocation_ids: NotRequired[list[str]]
