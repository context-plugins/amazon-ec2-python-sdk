from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_launch_template_version_api import (
    CodeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)


class ResponseError(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(default=UNSET, alias="Code")
    """The error code."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The error message, if applicable."""


class ResponseErrorDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    message: NotRequired[str]
