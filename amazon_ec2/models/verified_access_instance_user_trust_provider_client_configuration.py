from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_verified_access_instance_user_trust_provider_client_configuration import (
    TypeVerifiedAccessInstanceUserTrustProviderClientConfigurationOrStr,
)


class VerifiedAccessInstanceUserTrustProviderClientConfiguration(SdkBaseModel):
    type_: Optional[TypeVerifiedAccessInstanceUserTrustProviderClientConfigurationOrStr] = Field(
        default=UNSET, alias="Type"
    )
    """The trust provider type."""

    scopes: Optional[str] = Field(default=UNSET, alias="Scopes")
    """The set of user claims to be requested from the IdP."""

    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """The OIDC issuer identifier of the IdP."""

    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="AuthorizationEndpoint")
    """The authorization endpoint of the IdP."""

    public_signing_key_endpoint: Optional[str] = Field(default=UNSET, alias="PublicSigningKeyEndpoint")
    """The public signing key endpoint."""

    token_endpoint: Optional[str] = Field(default=UNSET, alias="TokenEndpoint")
    """The token endpoint of the IdP."""

    user_info_endpoint: Optional[str] = Field(default=UNSET, alias="UserInfoEndpoint")
    """The user info endpoint of the IdP."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The OAuth 2.0 client identifier."""

    client_secret: Optional[str] = Field(default=UNSET, alias="ClientSecret")
    """The OAuth 2.0 client secret."""

    pkce_enabled: Optional[bool] = Field(default=UNSET, alias="PkceEnabled")
    """Indicates whether Proof of Key Code Exchange (PKCE) is enabled."""


class VerifiedAccessInstanceUserTrustProviderClientConfigurationDict(TypedDict):
    type_: NotRequired[TypeVerifiedAccessInstanceUserTrustProviderClientConfigurationOrStr]
    scopes: NotRequired[str]
    issuer: NotRequired[str]
    authorization_endpoint: NotRequired[str]
    public_signing_key_endpoint: NotRequired[str]
    token_endpoint: NotRequired[str]
    user_info_endpoint: NotRequired[str]
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
    pkce_enabled: NotRequired[bool]
