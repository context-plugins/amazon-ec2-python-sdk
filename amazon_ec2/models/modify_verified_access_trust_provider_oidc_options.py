from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVerifiedAccessTrustProviderOidcOptions(SdkBaseModel):
    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """The OIDC issuer."""

    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="AuthorizationEndpoint")
    """The OIDC authorization endpoint."""

    token_endpoint: Optional[str] = Field(default=UNSET, alias="TokenEndpoint")
    """The OIDC token endpoint."""

    user_info_endpoint: Optional[str] = Field(default=UNSET, alias="UserInfoEndpoint")
    """The OIDC user info endpoint."""

    client_id: Optional[str] = Field(default=UNSET, alias="ClientId")
    """The client identifier."""

    client_secret: Optional[str] = Field(default=UNSET, alias="ClientSecret")
    """The client secret."""

    scope: Optional[str] = Field(default=UNSET, alias="Scope")
    """OpenID Connect (OIDC) scopes are used by an application during authentication to authorize access to a user's
    details. Each scope returns a specific set of user attributes."""


class ModifyVerifiedAccessTrustProviderOidcOptionsDict(TypedDict):
    issuer: NotRequired[str]
    authorization_endpoint: NotRequired[str]
    token_endpoint: NotRequired[str]
    user_info_endpoint: NotRequired[str]
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
    scope: NotRequired[str]
