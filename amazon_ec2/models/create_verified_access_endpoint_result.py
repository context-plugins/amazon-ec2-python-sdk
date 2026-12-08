from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_endpoint import VerifiedAccessEndpoint, VerifiedAccessEndpointDict


class CreateVerifiedAccessEndpointResult(SdkBaseModel):
    verified_access_endpoint: Optional[VerifiedAccessEndpoint] = Field(default=UNSET, alias="VerifiedAccessEndpoint")


class CreateVerifiedAccessEndpointResultDict(TypedDict):
    verified_access_endpoint: NotRequired[VerifiedAccessEndpointDict]
