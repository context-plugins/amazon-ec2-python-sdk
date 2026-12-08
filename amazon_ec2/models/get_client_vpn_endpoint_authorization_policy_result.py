from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.shadow_mode import ShadowModeOrStr
from .enums.status_amazon_elastic_compute_cloud_client_vpn_endpoint_authorization_policy_api import (
    StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApiOrStr,
)


class GetClientVpnEndpointAuthorizationPolicyResult(SdkBaseModel):
    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The authorization policy document, written in the Cedar policy language."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the authorization policy."""

    shadow_mode: Optional[ShadowModeOrStr] = Field(default=UNSET, alias="ShadowMode")
    """Specifies whether the authorization policy is evaluated in shadow mode. Possible values include: enabled - The
    authorization policy is evaluated and the results are logged, but access is not enforced. disabled - The
    authorization policy is enforced."""

    status: Optional[StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApiOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """The current state of the authorization policy."""


class GetClientVpnEndpointAuthorizationPolicyResultDict(TypedDict):
    client_vpn_endpoint_id: NotRequired[str]
    policy_document: NotRequired[str]
    description: NotRequired[str]
    shadow_mode: NotRequired[ShadowModeOrStr]
    status: NotRequired[StatusAmazonElasticComputeCloudClientVpnEndpointAuthorizationPolicyApiOrStr]
