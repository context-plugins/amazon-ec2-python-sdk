from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.device_trust_provider_type import DeviceTrustProviderTypeOrStr
from .enums.trust_provider_type_verified_access_trust_provider_condensed import (
    TrustProviderTypeVerifiedAccessTrustProviderCondensedOrStr,
)
from .enums.user_trust_provider_type import UserTrustProviderTypeOrStr


class VerifiedAccessTrustProviderCondensedAmazonElasticComputeCloudVerifiedAccessTrustProviderApi(SdkBaseModel):
    verified_access_trust_provider_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessTrustProviderId")
    """The ID of the trust provider."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of trust provider."""

    trust_provider_type: Optional[TrustProviderTypeVerifiedAccessTrustProviderCondensedOrStr] = Field(
        default=UNSET, alias="TrustProviderType"
    )
    """The type of trust provider (user- or device-based)."""

    user_trust_provider_type: Optional[UserTrustProviderTypeOrStr] = Field(default=UNSET, alias="UserTrustProviderType")
    """The type of user-based trust provider."""

    device_trust_provider_type: Optional[DeviceTrustProviderTypeOrStr] = Field(
        default=UNSET, alias="DeviceTrustProviderType"
    )
    """The type of device-based trust provider."""


class VerifiedAccessTrustProviderCondensedAmazonElasticComputeCloudVerifiedAccessTrustProviderApiDict(TypedDict):
    verified_access_trust_provider_id: NotRequired[str]
    description: NotRequired[str]
    trust_provider_type: NotRequired[TrustProviderTypeVerifiedAccessTrustProviderCondensedOrStr]
    user_trust_provider_type: NotRequired[UserTrustProviderTypeOrStr]
    device_trust_provider_type: NotRequired[DeviceTrustProviderTypeOrStr]
