from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FederatedAuthentication(SdkBaseModel):
    saml_provider_arn: Optional[str] = Field(default=UNSET, alias="SamlProviderArn")
    """The Amazon Resource Name (ARN) of the IAM SAML identity provider."""

    self_service_saml_provider_arn: Optional[str] = Field(default=UNSET, alias="SelfServiceSamlProviderArn")
    """The Amazon Resource Name (ARN) of the IAM SAML identity provider for the self-service portal."""


class FederatedAuthenticationDict(TypedDict):
    saml_provider_arn: NotRequired[str]
    self_service_saml_provider_arn: NotRequired[str]
