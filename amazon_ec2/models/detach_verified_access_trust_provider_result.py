from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_instance import VerifiedAccessInstance, VerifiedAccessInstanceDict
from .verified_access_trust_provider import VerifiedAccessTrustProvider, VerifiedAccessTrustProviderDict


class DetachVerifiedAccessTrustProviderResult(SdkBaseModel):
    verified_access_trust_provider: Optional[VerifiedAccessTrustProvider] = Field(
        default=UNSET, alias="VerifiedAccessTrustProvider"
    )
    verified_access_instance: Optional[VerifiedAccessInstance] = Field(default=UNSET, alias="VerifiedAccessInstance")


class DetachVerifiedAccessTrustProviderResultDict(TypedDict):
    verified_access_trust_provider: NotRequired[VerifiedAccessTrustProviderDict]
    verified_access_instance: NotRequired[VerifiedAccessInstanceDict]
