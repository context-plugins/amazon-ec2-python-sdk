from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVerifiedAccessNativeApplicationOidcOptions(SdkBaseModel):
    public_signing_key_endpoint: Optional[str] = Field(default=UNSET, alias="PublicSigningKeyEndpoint")
    """The public signing key endpoint."""

    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """The OIDC issuer identifier of the IdP."""

    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="AuthorizationEndpoint")
    """The authorization endpoint of the IdP."""

    token_endpoint: Optional[str] = Field(default=UNSET, alias="TokenEndpoint")
    """The token endpoint of the IdP."""

    user_info_endpoint: Optional[str] = Field(default=UNSET, alias="UserInfoEndpoint")
    """The user info endpoint of the IdP."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The OAuth 2.0 client identifier."""

    client_secret: Optional[str] = Field(default=UNSET, alias="ClientSecret")
    """The OAuth 2.0 client secret."""

    scope: Optional[str] = Field(default=UNSET, alias="Scope")
    """The set of user claims to be requested from the IdP."""


class ModifyVerifiedAccessNativeApplicationOidcOptionsDict(TypedDict):
    public_signing_key_endpoint: NotRequired[str]
    issuer: NotRequired[str]
    authorization_endpoint: NotRequired[str]
    token_endpoint: NotRequired[str]
    user_info_endpoint: NotRequired[str]
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
    scope: NotRequired[str]
