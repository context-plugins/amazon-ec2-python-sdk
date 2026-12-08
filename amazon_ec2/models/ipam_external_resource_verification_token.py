from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_ipam_external_resource_verification_token_api import (
    StateAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApiOrStr,
)
from .enums.status_amazon_elastic_compute_cloud_ipam_external_resource_verification_token_api import (
    StatusAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class IpamExternalResourceVerificationToken(SdkBaseModel):
    ipam_external_resource_verification_token_id: Optional[str] = Field(
        default=UNSET, alias="IpamExternalResourceVerificationTokenId"
    )
    """The ID of the token."""

    ipam_external_resource_verification_token_arn: Optional[str] = Field(
        default=UNSET, alias="IpamExternalResourceVerificationTokenArn"
    )
    """Token ARN."""

    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """The ID of the IPAM that created the token."""

    ipam_arn: Optional[str] = Field(default=UNSET, alias="IpamArn")
    """ARN of the IPAM that created the token."""

    ipam_region: Optional[str] = Field(default=UNSET, alias="IpamRegion")
    """Region of the IPAM that created the token."""

    token_value: Optional[str] = Field(default=UNSET, alias="TokenValue")
    """Token value."""

    token_name: Optional[str] = Field(default=UNSET, alias="TokenName")
    """Token name."""

    not_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NotAfter")
    """Token expiration."""

    status: Optional[StatusAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApiOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """Token status."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Token tags."""

    state: Optional[StateAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """Token state."""


class IpamExternalResourceVerificationTokenDict(TypedDict):
    ipam_external_resource_verification_token_id: NotRequired[str]
    ipam_external_resource_verification_token_arn: NotRequired[str]
    ipam_id: NotRequired[str]
    ipam_arn: NotRequired[str]
    ipam_region: NotRequired[str]
    token_value: NotRequired[str]
    token_name: NotRequired[str]
    not_after: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApiOrStr]
    tags: NotRequired[list[TagModelDict]]
    state: NotRequired[StateAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApiOrStr]
