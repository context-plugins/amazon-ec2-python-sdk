from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.address_family_ipam_prefix_list_resolver import AddressFamilyIpamPrefixListResolverOrStr
from .enums.last_version_creation_status import LastVersionCreationStatusOrStr
from .enums.state_amazon_elastic_compute_cloud_ipam_prefix_list_resolver_api import (
    StateAmazonElasticComputeCloudIpamPrefixListResolverApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class IpamPrefixListResolver(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the IPAM prefix list resolver."""

    ipam_prefix_list_resolver_id: Optional[str] = Field(default=UNSET, alias="IpamPrefixListResolverId")
    """The ID of the IPAM prefix list resolver."""

    ipam_prefix_list_resolver_arn: Optional[str] = Field(default=UNSET, alias="IpamPrefixListResolverArn")
    """The Amazon Resource Name (ARN) of the IPAM prefix list resolver."""

    ipam_arn: Optional[str] = Field(default=UNSET, alias="IpamArn")
    """The Amazon Resource Name (ARN) of the IPAM associated with this resolver."""

    ipam_region: Optional[str] = Field(default=UNSET, alias="IpamRegion")
    """The Amazon Web Services Region where the associated IPAM is located."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the IPAM prefix list resolver."""

    address_family: Optional[AddressFamilyIpamPrefixListResolverOrStr] = Field(default=UNSET, alias="AddressFamily")
    """The address family (IPv4 or IPv6) for the IPAM prefix list resolver."""

    state: Optional[StateAmazonElasticComputeCloudIpamPrefixListResolverApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the IPAM prefix list resolver. Valid values include create-in-progress, create-complete,
    create-failed, modify-in-progress, modify-complete, modify-failed, delete-in-progress, delete-complete, and
    delete-failed."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the IPAM prefix list resolver."""

    last_version_creation_status: Optional[LastVersionCreationStatusOrStr] = Field(
        default=UNSET, alias="LastVersionCreationStatus"
    )
    """The status for the last time a version was created. Each version is a snapshot of what CIDRs matched your rules
    at that moment in time. The version number increments every time the CIDR list changes due to infrastructure
    changes."""

    last_version_creation_status_message: Optional[str] = Field(default=UNSET, alias="LastVersionCreationStatusMessage")
    """The status message for the last time a version was created. Each version is a snapshot of what CIDRs matched your
    rules at that moment in time. The version number increments every time the CIDR list changes due to infrastructure
    changes."""


class IpamPrefixListResolverDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_prefix_list_resolver_id: NotRequired[str]
    ipam_prefix_list_resolver_arn: NotRequired[str]
    ipam_arn: NotRequired[str]
    ipam_region: NotRequired[str]
    description: NotRequired[str]
    address_family: NotRequired[AddressFamilyIpamPrefixListResolverOrStr]
    state: NotRequired[StateAmazonElasticComputeCloudIpamPrefixListResolverApiOrStr]
    tags: NotRequired[list[TagModelDict]]
    last_version_creation_status: NotRequired[LastVersionCreationStatusOrStr]
    last_version_creation_status_message: NotRequired[str]
