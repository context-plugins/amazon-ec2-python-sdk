from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_spot_fleet_request_api import (
    CodeAmazonElasticComputeCloudSpotFleetRequestApiOrStr,
)


class CancelSpotFleetRequestsError(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudSpotFleetRequestApiOrStr] = Field(default=UNSET, alias="Code")
    """The error code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The description for the error code."""


class CancelSpotFleetRequestsErrorDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudSpotFleetRequestApiOrStr]
    message: NotRequired[str]
