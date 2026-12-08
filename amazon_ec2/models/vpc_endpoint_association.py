from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dns_entry import DnsEntry, DnsEntryDict
from .tag_model import TagModel, TagModelDict


class VpcEndpointAssociation(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the VPC endpoint association."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The ID of the VPC endpoint."""

    service_network_arn: Optional[str] = Field(default=UNSET, alias="ServiceNetworkArn")
    """The Amazon Resource Name (ARN) of the service network."""

    service_network_name: Optional[str] = Field(default=UNSET, alias="ServiceNetworkName")
    """The name of the service network."""

    associated_resource_accessibility: Optional[str] = Field(default=UNSET, alias="AssociatedResourceAccessibility")
    """The connectivity status of the resources associated to a VPC endpoint. The resource is accessible if the
    associated resource configuration is AVAILABLE, otherwise the resource is inaccessible."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """A message related to why an VPC endpoint association failed."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """An error code related to why an VPC endpoint association failed."""

    dns_entry: Optional[DnsEntry] = Field(default=UNSET, alias="DnsEntry")
    private_dns_entry: Optional[DnsEntry] = Field(default=UNSET, alias="PrivateDnsEntry")
    associated_resource_arn: Optional[str] = Field(default=UNSET, alias="AssociatedResourceArn")
    """The Amazon Resource Name (ARN) of the associated resource."""

    resource_configuration_group_arn: Optional[str] = Field(default=UNSET, alias="ResourceConfigurationGroupArn")
    """The Amazon Resource Name (ARN) of the resource configuration group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the VPC endpoint association."""


class VpcEndpointAssociationDict(TypedDict):
    id: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    service_network_arn: NotRequired[str]
    service_network_name: NotRequired[str]
    associated_resource_accessibility: NotRequired[str]
    failure_reason: NotRequired[str]
    failure_code: NotRequired[str]
    dns_entry: NotRequired[DnsEntryDict]
    private_dns_entry: NotRequired[DnsEntryDict]
    associated_resource_arn: NotRequired[str]
    resource_configuration_group_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
