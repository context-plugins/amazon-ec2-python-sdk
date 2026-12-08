from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_discovery_status import ResourceDiscoveryStatusOrStr
from .enums.state_amazon_elastic_compute_cloud_ipam_resource_discovery_api import (
    StateAmazonElasticComputeCloudIpamResourceDiscoveryApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class IpamResourceDiscoveryAssociation(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the resource discovery owner."""

    ipam_resource_discovery_association_id: Optional[str] = Field(
        default=UNSET, alias="IpamResourceDiscoveryAssociationId"
    )
    """The resource discovery association ID."""

    ipam_resource_discovery_association_arn: Optional[str] = Field(
        default=UNSET, alias="IpamResourceDiscoveryAssociationArn"
    )
    """The resource discovery association Amazon Resource Name (ARN)."""

    ipam_resource_discovery_id: Optional[str] = Field(default=UNSET, alias="IpamResourceDiscoveryId")
    """The resource discovery ID."""

    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """The IPAM ID."""

    ipam_arn: Optional[str] = Field(default=UNSET, alias="IpamArn")
    """The IPAM ARN."""

    ipam_region: Optional[str] = Field(default=UNSET, alias="IpamRegion")
    """The IPAM home Region."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Defines if the resource discovery is the default. When you create an IPAM, a default resource discovery is
    created for your IPAM and it's associated with your IPAM."""

    resource_discovery_status: Optional[ResourceDiscoveryStatusOrStr] = Field(
        default=UNSET, alias="ResourceDiscoveryStatus"
    )
    """The resource discovery status. active - Connection or permissions required to read the results of the resource
    discovery are intact. not-found - Connection or permissions required to read the results of the resource discovery
    are broken. This may happen if the owner of the resource discovery stopped sharing it or deleted the resource
    discovery. Verify the resource discovery still exists and the Amazon Web Services RAM resource share is still
    intact."""

    state: Optional[StateAmazonElasticComputeCloudIpamResourceDiscoveryApiOrStr] = Field(default=UNSET, alias="State")
    """The lifecycle state of the association when you associate or disassociate a resource discovery.
    associate-in-progress - Resource discovery is being associated. associate-complete - Resource discovery association
    is complete. associate-failed - Resource discovery association has failed. disassociate-in-progress - Resource
    discovery is being disassociated. disassociate-complete - Resource discovery disassociation is complete.
    disassociate-failed - Resource discovery disassociation has failed. isolate-in-progress - Amazon Web Services
    account that created the resource discovery association has be"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key and an optional
    value. You can use tags to search and filter your resources or track your Amazon Web Services costs."""


class IpamResourceDiscoveryAssociationDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_resource_discovery_association_id: NotRequired[str]
    ipam_resource_discovery_association_arn: NotRequired[str]
    ipam_resource_discovery_id: NotRequired[str]
    ipam_id: NotRequired[str]
    ipam_arn: NotRequired[str]
    ipam_region: NotRequired[str]
    is_default: NotRequired[bool]
    resource_discovery_status: NotRequired[ResourceDiscoveryStatusOrStr]
    state: NotRequired[StateAmazonElasticComputeCloudIpamResourceDiscoveryApiOrStr]
    tags: NotRequired[list[TagModelDict]]
