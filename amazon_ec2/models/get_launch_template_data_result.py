from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_launch_template_data_amazon_elastic_compute_cloud_operations_api import (
    ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApi,
    ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApiDict,
)


class GetLaunchTemplateDataResult(SdkBaseModel):
    launch_template_data: Optional[ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="LaunchTemplateData"
    )


class GetLaunchTemplateDataResultDict(TypedDict):
    launch_template_data: NotRequired[ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApiDict]
