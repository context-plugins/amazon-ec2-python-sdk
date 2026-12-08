from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trust_provider_type import TrustProviderTypeOrStr


class ClientVpnTrustProviderRequest(SdkBaseModel):
    trust_provider_type: Optional[TrustProviderTypeOrStr] = Field(default=UNSET, alias="TrustProviderType")
    """The type of the device trust provider. Possible values include: crowdstrike - CrowdStrike device trust provider.
    jamf - Jamf device trust provider. jumpcloud - JumpCloud device trust provider."""

    tenant_id: Optional[str] = Field(default=UNSET, alias="TenantId")
    """The tenant ID associated with your device trust provider account."""

    public_signing_key_url: Optional[str] = Field(default=UNSET, alias="PublicSigningKeyUrl")
    """The URL of the public signing key that is used to verify the identity token issued by the device trust
    provider."""


class ClientVpnTrustProviderRequestDict(TypedDict):
    trust_provider_type: NotRequired[TrustProviderTypeOrStr]
    tenant_id: NotRequired[str]
    public_signing_key_url: NotRequired[str]
