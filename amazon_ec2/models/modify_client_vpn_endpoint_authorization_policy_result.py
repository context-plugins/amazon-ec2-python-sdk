from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_elastic_compute_cloud_client_vpn_endpoint_authorization_policy_api import (
    StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApiOrStr,
)


class ModifyClientVpnEndpointAuthorizationPolicyResult(SdkBaseModel):
    status: Optional[StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApiOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """The current state of the authorization policy."""


class ModifyClientVpnEndpointAuthorizationPolicyResultDict(TypedDict):
    status: NotRequired[StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApiOrStr]
