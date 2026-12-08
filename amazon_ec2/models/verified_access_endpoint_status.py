from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_verified_access_endpoint_api import (
    CodeAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr,
)


class VerifiedAccessEndpointStatus(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr] = Field(default=UNSET, alias="Code")
    """The status code of the Verified Access endpoint."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The status message of the Verified Access endpoint."""


class VerifiedAccessEndpointStatusDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr]
    message: NotRequired[str]
