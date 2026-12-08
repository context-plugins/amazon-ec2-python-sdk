from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payer_responsibility import PayerResponsibilityOrStr
from .enums.service_state import ServiceStateOrStr
from .enums.supported_ip_address_type import SupportedIpAddressTypeOrStr
from .private_dns_name_configuration import PrivateDnsNameConfiguration, PrivateDnsNameConfigurationDict
from .service_type_detail import ServiceTypeDetail, ServiceTypeDetailDict
from .supported_region_detail import SupportedRegionDetail, SupportedRegionDetailDict
from .tag_model import TagModel, TagModelDict


class ServiceConfiguration(SdkBaseModel):
    service_type: Optional[list[ServiceTypeDetail]] = Field(default=UNSET, alias="ServiceType")
    """The type of service."""

    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the service."""

    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the service."""

    service_state: Optional[ServiceStateOrStr] = Field(default=UNSET, alias="ServiceState")
    """The service state."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The IDs of the Availability Zones in which the service is available. Either AvailabilityZone or
    AvailabilityZoneId can be specified, but not both"""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones in which the service is available. Either AvailabilityZone or AvailabilityZoneId can be
    specified, but not both"""

    acceptance_required: Optional[bool] = Field(default=UNSET, alias="AcceptanceRequired")
    """Indicates whether requests from other Amazon Web Services accounts to create an endpoint to the service must
    first be accepted."""

    manages_vpc_endpoints: Optional[bool] = Field(default=UNSET, alias="ManagesVpcEndpoints")
    """Indicates whether the service manages its VPC endpoints. Management of the service VPC endpoints using the VPC
    endpoint API is restricted."""

    network_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="NetworkLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of the Network Load Balancers for the service."""

    gateway_load_balancer_arns: Optional[list[str]] = Field(default=UNSET, alias="GatewayLoadBalancerArns")
    """The Amazon Resource Names (ARNs) of the Gateway Load Balancers for the service."""

    supported_ip_address_types: Optional[list[SupportedIpAddressTypeOrStr]] = Field(
        default=UNSET, alias="SupportedIpAddressTypes"
    )
    """The supported IP address types."""

    base_endpoint_dns_names: Optional[list[str]] = Field(default=UNSET, alias="BaseEndpointDnsNames")
    """The DNS names for the service."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name for the service."""

    private_dns_name_configuration: Optional[PrivateDnsNameConfiguration] = Field(
        default=UNSET, alias="PrivateDnsNameConfiguration"
    )
    payer_responsibility: Optional[PayerResponsibilityOrStr] = Field(default=UNSET, alias="PayerResponsibility")
    """The payer responsibility."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the service."""

    supported_regions: Optional[list[SupportedRegionDetail]] = Field(default=UNSET, alias="SupportedRegions")
    """The supported Regions."""

    remote_access_enabled: Optional[bool] = Field(default=UNSET, alias="RemoteAccessEnabled")
    """Indicates whether consumers can access the service from a Region other than the Region where the service is
    hosted."""


class ServiceConfigurationDict(TypedDict):
    service_type: NotRequired[list[ServiceTypeDetailDict]]
    service_id: NotRequired[str]
    service_name: NotRequired[str]
    service_state: NotRequired[ServiceStateOrStr]
    availability_zone_ids: NotRequired[list[str]]
    availability_zones: NotRequired[list[str]]
    acceptance_required: NotRequired[bool]
    manages_vpc_endpoints: NotRequired[bool]
    network_load_balancer_arns: NotRequired[list[str]]
    gateway_load_balancer_arns: NotRequired[list[str]]
    supported_ip_address_types: NotRequired[list[SupportedIpAddressTypeOrStr]]
    base_endpoint_dns_names: NotRequired[list[str]]
    private_dns_name: NotRequired[str]
    private_dns_name_configuration: NotRequired[PrivateDnsNameConfigurationDict]
    payer_responsibility: NotRequired[PayerResponsibilityOrStr]
    tags: NotRequired[list[TagModelDict]]
    supported_regions: NotRequired[list[SupportedRegionDetailDict]]
    remote_access_enabled: NotRequired[bool]
