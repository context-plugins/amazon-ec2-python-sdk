from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_elastic_compute_cloud_nat_gateway_api import StatusAmazonElasticComputeCloudNatGatewayApiOrStr


class NatGatewayAddress(SdkBaseModel):
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """[Public NAT gateway only] The allocation ID of the Elastic IP address that's associated with the NAT gateway."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface associated with the NAT gateway."""

    private_ip: Optional[str] = Field(default=UNSET, alias="PrivateIp")
    """The private IP address associated with the NAT gateway."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """[Public NAT gateway only] The Elastic IP address associated with the NAT gateway."""

    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """[Public NAT gateway only] The association ID of the Elastic IP address that's associated with the NAT gateway."""

    is_primary: Optional[bool] = Field(default=UNSET, alias="IsPrimary")
    """Defines if the IP address is the primary address."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """The address failure message."""

    status: Optional[StatusAmazonElasticComputeCloudNatGatewayApiOrStr] = Field(default=UNSET, alias="Status")
    """The address status."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where this Elastic IP address (EIP) is being used to handle outbound NAT traffic."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone where this Elastic IP address (EIP) is being used to handle outbound NAT traffic.
    Use this instead of AvailabilityZone for consistent identification of AZs across Amazon Web Services Regions."""


class NatGatewayAddressDict(TypedDict):
    allocation_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    private_ip: NotRequired[str]
    public_ip: NotRequired[str]
    association_id: NotRequired[str]
    is_primary: NotRequired[bool]
    failure_message: NotRequired[str]
    status: NotRequired[StatusAmazonElasticComputeCloudNatGatewayApiOrStr]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
