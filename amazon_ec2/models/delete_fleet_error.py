from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_fleet_api import CodeAmazonElasticComputeCloudFleetApiOrStr


class DeleteFleetError(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudFleetApiOrStr] = Field(default=UNSET, alias="Code")
    """The error code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The description for the error code."""


class DeleteFleetErrorDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudFleetApiOrStr]
    message: NotRequired[str]
