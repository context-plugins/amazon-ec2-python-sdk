from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payer_responsibility import PayerResponsibilityOrStr
from .enums.private_dns_name_verification_state import PrivateDnsNameVerificationStateOrStr
from .enums.supported_ip_address_type import SupportedIpAddressTypeOrStr
from .private_dns_details import PrivateDnsDetails, PrivateDnsDetailsDict
from .service_type_detail import ServiceTypeDetail, ServiceTypeDetailDict
from .tag_model import TagModel, TagModelDict


class ServiceDetail(SdkBaseModel):
    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the service."""

    service_id: Optional[str] = Field(default=UNSET, alias="ServiceId")
    """The ID of the endpoint service."""

    service_type: Optional[list[ServiceTypeDetail]] = Field(default=UNSET, alias="ServiceType")
    """The type of service."""

    service_region: Optional[str] = Field(default=UNSET, alias="ServiceRegion")
    """The Region where the service is hosted."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The IDs of the Availability Zones in which the service is available. Either AvailabilityZone or
    AvailabilityZoneId can be specified, but not both"""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones in which the service is available. Either AvailabilityZone or AvailabilityZoneId can be
    specified, but not both"""

    owner: Optional[str] = Field(default=UNSET, alias="Owner")
    """The Amazon Web Services account ID of the service owner."""

    base_endpoint_dns_names: Optional[list[str]] = Field(default=UNSET, alias="BaseEndpointDnsNames")
    """The DNS names for the service."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name for the service."""

    private_dns_names: Optional[list[PrivateDnsDetails]] = Field(default=UNSET, alias="PrivateDnsNames")
    """The private DNS names assigned to the VPC endpoint service."""

    vpc_endpoint_policy_supported: Optional[bool] = Field(default=UNSET, alias="VpcEndpointPolicySupported")
    """Indicates whether the service supports endpoint policies."""

    acceptance_required: Optional[bool] = Field(default=UNSET, alias="AcceptanceRequired")
    """Indicates whether VPC endpoint connection requests to the service must be accepted by the service owner."""

    manages_vpc_endpoints: Optional[bool] = Field(default=UNSET, alias="ManagesVpcEndpoints")
    """Indicates whether the service manages its VPC endpoints. Management of the service VPC endpoints using the VPC
    endpoint API is restricted."""

    payer_responsibility: Optional[PayerResponsibilityOrStr] = Field(default=UNSET, alias="PayerResponsibility")
    """The payer responsibility."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the service."""

    private_dns_name_verification_state: Optional[PrivateDnsNameVerificationStateOrStr] = Field(
        default=UNSET, alias="PrivateDnsNameVerificationState"
    )
    """The verification state of the VPC endpoint service. Consumers of the endpoint service cannot use the private name
    when the state is not verified."""

    supported_ip_address_types: Optional[list[SupportedIpAddressTypeOrStr]] = Field(
        default=UNSET, alias="SupportedIpAddressTypes"
    )
    """The supported IP address types."""


class ServiceDetailDict(TypedDict):
    service_name: NotRequired[str]
    service_id: NotRequired[str]
    service_type: NotRequired[list[ServiceTypeDetailDict]]
    service_region: NotRequired[str]
    availability_zone_ids: NotRequired[list[str]]
    availability_zones: NotRequired[list[str]]
    owner: NotRequired[str]
    base_endpoint_dns_names: NotRequired[list[str]]
    private_dns_name: NotRequired[str]
    private_dns_names: NotRequired[list[PrivateDnsDetailsDict]]
    vpc_endpoint_policy_supported: NotRequired[bool]
    acceptance_required: NotRequired[bool]
    manages_vpc_endpoints: NotRequired[bool]
    payer_responsibility: NotRequired[PayerResponsibilityOrStr]
    tags: NotRequired[list[TagModelDict]]
    private_dns_name_verification_state: NotRequired[PrivateDnsNameVerificationStateOrStr]
    supported_ip_address_types: NotRequired[list[SupportedIpAddressTypeOrStr]]
