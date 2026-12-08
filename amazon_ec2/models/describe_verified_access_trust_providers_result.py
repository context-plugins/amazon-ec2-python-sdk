from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_trust_provider import VerifiedAccessTrustProvider, VerifiedAccessTrustProviderDict


class DescribeVerifiedAccessTrustProvidersResult(SdkBaseModel):
    verified_access_trust_providers: Optional[list[VerifiedAccessTrustProvider]] = Field(
        default=UNSET, alias="VerifiedAccessTrustProviders"
    )
    """Details about the Verified Access trust providers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVerifiedAccessTrustProvidersResultDict(TypedDict):
    verified_access_trust_providers: NotRequired[list[VerifiedAccessTrustProviderDict]]
    next_token: NotRequired[str]
