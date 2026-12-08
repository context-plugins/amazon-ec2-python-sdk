from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateVerifiedAccessTrustProviderDeviceOptions(SdkBaseModel):
    tenant_id: Optional[str] = Field(default=UNSET, alias="TenantId")
    """The ID of the tenant application with the device-identity provider."""

    public_signing_key_url: Optional[str] = Field(default=UNSET, alias="PublicSigningKeyUrl")
    """The URL Amazon Web Services Verified Access will use to verify the authenticity of the device tokens."""


class CreateVerifiedAccessTrustProviderDeviceOptionsDict(TypedDict):
    tenant_id: NotRequired[str]
    public_signing_key_url: NotRequired[str]
