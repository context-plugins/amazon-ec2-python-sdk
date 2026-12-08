from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_ipam_policy_api import StateAmazonElasticComputeCloudIpamPolicyApiOrStr
from .tag_model import TagModel, TagModelDict


class IpamPolicy(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The account ID that owns the IPAM policy."""

    ipam_policy_id: Optional[str] = Field(default=UNSET, alias="IpamPolicyId")
    """The ID of the IPAM policy."""

    ipam_policy_arn: Optional[str] = Field(default=UNSET, alias="IpamPolicyArn")
    """The Amazon Resource Name (ARN) of the IPAM policy."""

    ipam_policy_region: Optional[str] = Field(default=UNSET, alias="IpamPolicyRegion")
    """The Region of the IPAM policy."""

    state: Optional[StateAmazonElasticComputeCloudIpamPolicyApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the IPAM policy."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A message about the state of the IPAM policy."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the IPAM policy."""

    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """The ID of the IPAM this policy belongs to."""


class IpamPolicyDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_policy_id: NotRequired[str]
    ipam_policy_arn: NotRequired[str]
    ipam_policy_region: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudIpamPolicyApiOrStr]
    state_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    ipam_id: NotRequired[str]
