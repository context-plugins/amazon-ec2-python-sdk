from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operation_amazon_elastic_compute_cloud_operations_api import (
    OperationAmazonElasticComputeCloudOperationsApiOrStr,
)
from .ipam_resource_tag import IpamResourceTag, IpamResourceTagDict


class IpamPrefixListResolverRuleCondition(SdkBaseModel):
    operation: Optional[OperationAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Operation")
    """The operation to perform when evaluating this condition. Valid values include equals, not-equals, contains, and
    not-contains."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The ID of the IPAM pool to match against. This condition selects CIDRs that belong to the specified IPAM pool."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the Amazon Web Services resource to match against. This condition selects CIDRs associated with the
    specified resource."""

    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The Amazon Web Services account ID that owns the resources to match against. This condition selects CIDRs from
    resources owned by the specified account."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The Amazon Web Services Region where the resources are located. This condition selects CIDRs from resources in
    the specified Region."""

    resource_tag: Optional[IpamResourceTag] = Field(default=UNSET, alias="ResourceTag")
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """A CIDR block to match against. This condition selects CIDRs that fall within or match the specified CIDR
    range."""


class IpamPrefixListResolverRuleConditionDict(TypedDict):
    operation: NotRequired[OperationAmazonElasticComputeCloudOperationsApiOrStr]
    ipam_pool_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_owner: NotRequired[str]
    resource_region: NotRequired[str]
    resource_tag: NotRequired[IpamResourceTagDict]
    cidr: NotRequired[str]
