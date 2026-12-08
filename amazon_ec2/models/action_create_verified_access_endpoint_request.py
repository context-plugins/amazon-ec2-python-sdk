from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_verified_access_endpoint_cidr_options import (
    CreateVerifiedAccessEndpointCidrOptions,
    CreateVerifiedAccessEndpointCidrOptionsDict,
)
from .create_verified_access_endpoint_eni_options import (
    CreateVerifiedAccessEndpointEniOptions,
    CreateVerifiedAccessEndpointEniOptionsDict,
)
from .create_verified_access_endpoint_load_balancer_options import (
    CreateVerifiedAccessEndpointLoadBalancerOptions,
    CreateVerifiedAccessEndpointLoadBalancerOptionsDict,
)
from .create_verified_access_endpoint_rds_options import (
    CreateVerifiedAccessEndpointRdsOptions,
    CreateVerifiedAccessEndpointRdsOptionsDict,
)
from .enums.endpoint_type import EndpointTypeOrStr
from .tag_specification import TagSpecification, TagSpecificationDict
from .verified_access_sse_specification_request import (
    VerifiedAccessSseSpecificationRequest,
    VerifiedAccessSseSpecificationRequestDict,
)


class ActionCreateVerifiedAccessEndpointRequest(SdkBaseModel):
    action: Literal["CreateVerifiedAccessEndpoint"] = Field(default="CreateVerifiedAccessEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_group_id: str = Field(alias="VerifiedAccessGroupId")
    """The ID of the Verified Access group to associate the endpoint with."""

    endpoint_type: EndpointTypeOrStr = Field(alias="EndpointType")
    """The type of Verified Access endpoint to create."""

    attachment_type: Literal["vpc"] = Field(default="vpc", alias="AttachmentType")
    """The type of attachment."""

    domain_certificate_arn: Optional[str] = Field(default=UNSET, alias="DomainCertificateArn")
    """The ARN of the public TLS/SSL certificate in Amazon Web Services Certificate Manager to associate with the
    endpoint. The CN in the certificate must match the DNS name your end users will use to reach your application."""

    application_domain: Optional[str] = Field(default=UNSET, alias="ApplicationDomain")
    """The DNS name for users to reach your application."""

    endpoint_domain_prefix: Optional[str] = Field(default=UNSET, alias="EndpointDomainPrefix")
    """A custom identifier that is prepended to the DNS name that is generated for the endpoint."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups to associate with the Verified Access endpoint. Required if AttachmentType is set
    to vpc."""

    load_balancer_options: Optional[CreateVerifiedAccessEndpointLoadBalancerOptions] = Field(
        default=UNSET, alias="LoadBalancerOptions"
    )
    network_interface_options: Optional[CreateVerifiedAccessEndpointEniOptions] = Field(
        default=UNSET, alias="NetworkInterfaceOptions"
    )
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Verified Access endpoint."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The Verified Access policy document."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the Verified Access endpoint."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    sse_specification: Optional[VerifiedAccessSseSpecificationRequest] = Field(default=UNSET, alias="SseSpecification")
    rds_options: Optional[CreateVerifiedAccessEndpointRdsOptions] = Field(default=UNSET, alias="RdsOptions")
    cidr_options: Optional[CreateVerifiedAccessEndpointCidrOptions] = Field(default=UNSET, alias="CidrOptions")


class ActionCreateVerifiedAccessEndpointRequestDict(TypedDict):
    action: Literal["CreateVerifiedAccessEndpoint"]
    version: Literal["2016-11-15"]
    verified_access_group_id: str
    endpoint_type: EndpointTypeOrStr
    attachment_type: Literal["vpc"]
    domain_certificate_arn: NotRequired[str]
    application_domain: NotRequired[str]
    endpoint_domain_prefix: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    load_balancer_options: NotRequired[CreateVerifiedAccessEndpointLoadBalancerOptionsDict]
    network_interface_options: NotRequired[CreateVerifiedAccessEndpointEniOptionsDict]
    description: NotRequired[str]
    policy_document: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    sse_specification: NotRequired[VerifiedAccessSseSpecificationRequestDict]
    rds_options: NotRequired[CreateVerifiedAccessEndpointRdsOptionsDict]
    cidr_options: NotRequired[CreateVerifiedAccessEndpointCidrOptionsDict]
