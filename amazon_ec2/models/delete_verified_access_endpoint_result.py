from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_endpoint import VerifiedAccessEndpoint, VerifiedAccessEndpointDict


class DeleteVerifiedAccessEndpointResult(SdkBaseModel):
    verified_access_endpoint: Optional[VerifiedAccessEndpoint] = Field(default=UNSET, alias="VerifiedAccessEndpoint")


class DeleteVerifiedAccessEndpointResultDict(TypedDict):
    verified_access_endpoint: NotRequired[VerifiedAccessEndpointDict]
