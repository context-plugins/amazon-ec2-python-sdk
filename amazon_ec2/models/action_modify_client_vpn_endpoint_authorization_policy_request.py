from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.shadow_mode_variant_tsgfxx import ShadowModeVariantTsgfxxOrStr


class ActionModifyClientVpnEndpointAuthorizationPolicyRequest(SdkBaseModel):
    action: Literal["ModifyClientVpnEndpointAuthorizationPolicy"] = Field(
        default="ModifyClientVpnEndpointAuthorizationPolicy", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The authorization policy document, written in the Cedar policy language. This parameter is required when you
    create the authorization policy for a Client VPN endpoint that does not already have one."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the authorization policy."""

    shadow_mode: Optional[ShadowModeVariantTsgfxxOrStr] = Field(default=UNSET, alias="ShadowMode")
    """Specifies whether the authorization policy is evaluated in shadow mode. Possible values include: enabled - The
    authorization policy is evaluated and the results are logged, but access is not enforced. disabled - The
    authorization policy is enforced. The default value is disabled."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyClientVpnEndpointAuthorizationPolicyRequestDict(TypedDict):
    action: Literal["ModifyClientVpnEndpointAuthorizationPolicy"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    policy_document: NotRequired[str]
    description: NotRequired[str]
    shadow_mode: NotRequired[ShadowModeVariantTsgfxxOrStr]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
