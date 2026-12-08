from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_trust_provider import VerifiedAccessTrustProvider, VerifiedAccessTrustProviderDict


class DeleteVerifiedAccessTrustProviderResult(SdkBaseModel):
    verified_access_trust_provider: Optional[VerifiedAccessTrustProvider] = Field(
        default=UNSET, alias="VerifiedAccessTrustProvider"
    )


class DeleteVerifiedAccessTrustProviderResultDict(TypedDict):
    verified_access_trust_provider: NotRequired[VerifiedAccessTrustProviderDict]
