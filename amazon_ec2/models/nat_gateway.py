from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_provision_zones import AutoProvisionZonesOrStr
from .enums.auto_scaling_ips import AutoScalingIpsOrStr
from .enums.availability_mode_nat_gateway import AvailabilityModeNatGatewayOrStr
from .enums.connectivity_type_nat_gateway import ConnectivityTypeNatGatewayOrStr
from .enums.state_amazon_elastic_compute_cloud_nat_gateway_api import StateAmazonElasticComputeCloudNatGatewayApiOrStr
from .nat_gateway_address import NatGatewayAddress, NatGatewayAddressDict
from .nat_gateway_attached_appliance import NatGatewayAttachedAppliance, NatGatewayAttachedApplianceDict
from .provisioned_bandwidth import ProvisionedBandwidth, ProvisionedBandwidthDict
from .tag_model import TagModel, TagModelDict


class NatGateway(SdkBaseModel):
    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time the NAT gateway was created."""

    delete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeleteTime")
    """The date and time the NAT gateway was deleted, if applicable."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """If the NAT gateway could not be created, specifies the error code for the failure.
    (InsufficientFreeAddressesInSubnet | Gateway.NotAttached | InvalidAllocationID.NotFound | Resource.AlreadyAssociated
    | InternalError | InvalidSubnetID.NotFound)"""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """If the NAT gateway could not be created, specifies the error message for the failure, that corresponds to the
    error code. For InsufficientFreeAddressesInSubnet: "Subnet has insufficient free addresses to create this NAT
    gateway" For Gateway.NotAttached: "Network vpc-xxxxxxxx has no Internet gateway attached" For
    InvalidAllocationID.NotFound: "Elastic IP address eipalloc-xxxxxxxx could not be associated with this NAT gateway"
    For Resource.AlreadyAssociated: "Elastic IP address eipalloc-xxxxxxxx is already associated" For InternalError:
    "Network interface eni-xxxxxxxx, created and used internall"""

    nat_gateway_addresses: Optional[list[NatGatewayAddress]] = Field(default=UNSET, alias="NatGatewayAddresses")
    """Information about the IP addresses and network interface associated with the NAT gateway."""

    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """The ID of the NAT gateway."""

    provisioned_bandwidth: Optional[ProvisionedBandwidth] = Field(default=UNSET, alias="ProvisionedBandwidth")
    state: Optional[StateAmazonElasticComputeCloudNatGatewayApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the NAT gateway. pending: The NAT gateway is being created and is not ready to process traffic.
    failed: The NAT gateway could not be created. Check the failureCode and failureMessage fields for the reason.
    available: The NAT gateway is able to process traffic. This status remains until you delete the NAT gateway, and
    does not indicate the health of the NAT gateway. deleting: The NAT gateway is in the process of being terminated and
    may still be processing traffic. deleted: The NAT gateway has been terminated and is no longer processing
    traffic."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet in which the NAT gateway is located."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC in which the NAT gateway is located."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the NAT gateway."""

    connectivity_type: Optional[ConnectivityTypeNatGatewayOrStr] = Field(default=UNSET, alias="ConnectivityType")
    """Indicates whether the NAT gateway supports public or private connectivity."""

    availability_mode: Optional[AvailabilityModeNatGatewayOrStr] = Field(default=UNSET, alias="AvailabilityMode")
    """Indicates whether this is a zonal (single-AZ) or regional (multi-AZ) NAT gateway. A zonal NAT gateway is a NAT
    Gateway that provides redundancy and scalability within a single availability zone. A regional NAT gateway is a
    single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing redundancy,
    scalability and availability across all the AZs in a Region. For more information, see Regional NAT gateways for
    automatic multi-AZ expansion in the Amazon VPC User Guide."""

    auto_scaling_ips: Optional[AutoScalingIpsOrStr] = Field(default=UNSET, alias="AutoScalingIps")
    """For regional NAT gateways only: Indicates whether Amazon Web Services automatically allocates additional Elastic
    IP addresses (EIPs) in an AZ when the NAT gateway needs more ports due to increased concurrent connections to a
    single destination from that AZ. For more information, see Regional NAT gateways for automatic multi-AZ expansion in
    the Amazon VPC User Guide."""

    auto_provision_zones: Optional[AutoProvisionZonesOrStr] = Field(default=UNSET, alias="AutoProvisionZones")
    """For regional NAT gateways only: Indicates whether Amazon Web Services automatically manages AZ coverage. When
    enabled, the NAT gateway associates EIPs in all AZs where your VPC has subnets to handle outbound NAT traffic,
    expands to new AZs when you create subnets there, and retracts from AZs where you've removed all subnets. When
    disabled, you must manually manage which AZs the NAT gateway supports and their corresponding EIPs. A regional NAT
    gateway is a single NAT Gateway that works across multiple availability zones (AZs) in your VPC, providing
    redundancy, scalability and availability acros"""

    attached_appliances: Optional[list[NatGatewayAttachedAppliance]] = Field(default=UNSET, alias="AttachedAppliances")
    """The proxy appliances attached to the NAT Gateway for filtering and inspecting traffic to prevent data
    exfiltration."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """For regional NAT gateways only, this is the ID of the NAT gateway."""


class NatGatewayDict(TypedDict):
    create_time: NotRequired[RFC3339DateTime]
    delete_time: NotRequired[RFC3339DateTime]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]
    nat_gateway_addresses: NotRequired[list[NatGatewayAddressDict]]
    nat_gateway_id: NotRequired[str]
    provisioned_bandwidth: NotRequired[ProvisionedBandwidthDict]
    state: NotRequired[StateAmazonElasticComputeCloudNatGatewayApiOrStr]
    subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    connectivity_type: NotRequired[ConnectivityTypeNatGatewayOrStr]
    availability_mode: NotRequired[AvailabilityModeNatGatewayOrStr]
    auto_scaling_ips: NotRequired[AutoScalingIpsOrStr]
    auto_provision_zones: NotRequired[AutoProvisionZonesOrStr]
    attached_appliances: NotRequired[list[NatGatewayAttachedApplianceDict]]
    route_table_id: NotRequired[str]
