from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attachment_type import AttachmentTypeOrStr
from .enums.endpoint_type_verified_access_endpoint import EndpointTypeVerifiedAccessEndpointOrStr
from .tag_model import TagModel, TagModelDict
from .verified_access_endpoint_cidr_options import (
    VerifiedAccessEndpointCidrOptions,
    VerifiedAccessEndpointCidrOptionsDict,
)
from .verified_access_endpoint_eni_options import VerifiedAccessEndpointEniOptions, VerifiedAccessEndpointEniOptionsDict
from .verified_access_endpoint_load_balancer_options import (
    VerifiedAccessEndpointLoadBalancerOptions,
    VerifiedAccessEndpointLoadBalancerOptionsDict,
)
from .verified_access_endpoint_rds_options import VerifiedAccessEndpointRdsOptions, VerifiedAccessEndpointRdsOptionsDict
from .verified_access_endpoint_status import VerifiedAccessEndpointStatus, VerifiedAccessEndpointStatusDict
from .verified_access_sse_specification_response import (
    VerifiedAccessSseSpecificationResponse,
    VerifiedAccessSseSpecificationResponseDict,
)


class VerifiedAccessEndpoint(SdkBaseModel):
    verified_access_instance_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessInstanceId")
    """The ID of the Amazon Web Services Verified Access instance."""

    verified_access_group_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessGroupId")
    """The ID of the Amazon Web Services Verified Access group."""

    verified_access_endpoint_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessEndpointId")
    """The ID of the Amazon Web Services Verified Access endpoint."""

    application_domain: Optional[str] = Field(default=UNSET, alias="ApplicationDomain")
    """The DNS name for users to reach your application."""

    endpoint_type: Optional[EndpointTypeVerifiedAccessEndpointOrStr] = Field(default=UNSET, alias="EndpointType")
    """The type of Amazon Web Services Verified Access endpoint. Incoming application requests will be sent to an IP
    address, load balancer or a network interface depending on the endpoint type specified."""

    attachment_type: Optional[AttachmentTypeOrStr] = Field(default=UNSET, alias="AttachmentType")
    """The type of attachment used to provide connectivity between the Amazon Web Services Verified Access endpoint and
    the application."""

    domain_certificate_arn: Optional[str] = Field(default=UNSET, alias="DomainCertificateArn")
    """The ARN of a public TLS/SSL certificate imported into or created with ACM."""

    endpoint_domain: Optional[str] = Field(default=UNSET, alias="EndpointDomain")
    """A DNS name that is generated for the endpoint."""

    device_validation_domain: Optional[str] = Field(default=UNSET, alias="DeviceValidationDomain")
    """Returned if endpoint has a device trust provider attached."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups for the endpoint."""

    load_balancer_options: Optional[VerifiedAccessEndpointLoadBalancerOptions] = Field(
        default=UNSET, alias="LoadBalancerOptions"
    )
    network_interface_options: Optional[VerifiedAccessEndpointEniOptions] = Field(
        default=UNSET, alias="NetworkInterfaceOptions"
    )
    status: Optional[VerifiedAccessEndpointStatus] = Field(default=UNSET, alias="Status")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Amazon Web Services Verified Access endpoint."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="LastUpdatedTime")
    """The last updated time."""

    deletion_time: Optional[str] = Field(default=UNSET, alias="DeletionTime")
    """The deletion time."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    sse_specification: Optional[VerifiedAccessSseSpecificationResponse] = Field(default=UNSET, alias="SseSpecification")
    rds_options: Optional[VerifiedAccessEndpointRdsOptions] = Field(default=UNSET, alias="RdsOptions")
    cidr_options: Optional[VerifiedAccessEndpointCidrOptions] = Field(default=UNSET, alias="CidrOptions")


class VerifiedAccessEndpointDict(TypedDict):
    verified_access_instance_id: NotRequired[str]
    verified_access_group_id: NotRequired[str]
    verified_access_endpoint_id: NotRequired[str]
    application_domain: NotRequired[str]
    endpoint_type: NotRequired[EndpointTypeVerifiedAccessEndpointOrStr]
    attachment_type: NotRequired[AttachmentTypeOrStr]
    domain_certificate_arn: NotRequired[str]
    endpoint_domain: NotRequired[str]
    device_validation_domain: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    load_balancer_options: NotRequired[VerifiedAccessEndpointLoadBalancerOptionsDict]
    network_interface_options: NotRequired[VerifiedAccessEndpointEniOptionsDict]
    status: NotRequired[VerifiedAccessEndpointStatusDict]
    description: NotRequired[str]
    creation_time: NotRequired[str]
    last_updated_time: NotRequired[str]
    deletion_time: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    sse_specification: NotRequired[VerifiedAccessSseSpecificationResponseDict]
    rds_options: NotRequired[VerifiedAccessEndpointRdsOptionsDict]
    cidr_options: NotRequired[VerifiedAccessEndpointCidrOptionsDict]
