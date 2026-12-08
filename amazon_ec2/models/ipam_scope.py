from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ipam_scope_type_amazon_elastic_compute_cloud_ipam_scope_api import (
    IpamScopeTypeAmazonElasticComputeCloudIpamScopeApiOrStr,
)
from .enums.state_amazon_elastic_compute_cloud_ipam_scope_api import StateAmazonElasticComputeCloudIpamScopeApiOrStr
from .ipam_scope_external_authority_configuration import (
    IpamScopeExternalAuthorityConfiguration,
    IpamScopeExternalAuthorityConfigurationDict,
)
from .tag_model import TagModel, TagModelDict


class IpamScope(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the owner of the scope."""

    ipam_scope_id: Optional[str] = Field(default=UNSET, alias="IpamScopeId")
    """The ID of the scope."""

    ipam_scope_arn: Optional[str] = Field(default=UNSET, alias="IpamScopeArn")
    """The Amazon Resource Name (ARN) of the scope."""

    ipam_arn: Optional[str] = Field(default=UNSET, alias="IpamArn")
    """The ARN of the IPAM."""

    ipam_region: Optional[str] = Field(default=UNSET, alias="IpamRegion")
    """The Amazon Web Services Region of the IPAM scope."""

    ipam_scope_type: Optional[IpamScopeTypeAmazonElasticComputeCloudIpamScopeApiOrStr] = Field(
        default=UNSET, alias="IpamScopeType"
    )
    """The type of the scope."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Defines if the scope is the default scope or not."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the scope."""

    pool_count: Optional[int] = Field(default=UNSET, alias="PoolCount")
    """The number of pools in the scope."""

    state: Optional[StateAmazonElasticComputeCloudIpamScopeApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the IPAM scope."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value."""

    external_authority_configuration: Optional[IpamScopeExternalAuthorityConfiguration] = Field(
        default=UNSET, alias="ExternalAuthorityConfiguration"
    )


class IpamScopeDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_scope_id: NotRequired[str]
    ipam_scope_arn: NotRequired[str]
    ipam_arn: NotRequired[str]
    ipam_region: NotRequired[str]
    ipam_scope_type: NotRequired[IpamScopeTypeAmazonElasticComputeCloudIpamScopeApiOrStr]
    is_default: NotRequired[bool]
    description: NotRequired[str]
    pool_count: NotRequired[int]
    state: NotRequired[StateAmazonElasticComputeCloudIpamScopeApiOrStr]
    tags: NotRequired[list[TagModelDict]]
    external_authority_configuration: NotRequired[IpamScopeExternalAuthorityConfigurationDict]
