from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVerifiedAccessTrustProviderDeviceOptions(SdkBaseModel):
    public_signing_key_url: Optional[str] = Field(default=UNSET, alias="PublicSigningKeyUrl")
    """The URL Amazon Web Services Verified Access will use to verify the authenticity of the device tokens."""


class ModifyVerifiedAccessTrustProviderDeviceOptionsDict(TypedDict):
    public_signing_key_url: NotRequired[str]
