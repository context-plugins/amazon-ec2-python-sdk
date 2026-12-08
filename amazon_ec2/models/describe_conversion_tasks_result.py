from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversion_task_amazon_elastic_compute_cloud_operations_api import (
    ConversionTaskAmazonElasticComputeCloudOperationsApi,
    ConversionTaskAmazonElasticComputeCloudOperationsApiDict,
)


class DescribeConversionTasksResult(SdkBaseModel):
    conversion_tasks: Optional[list[ConversionTaskAmazonElasticComputeCloudOperationsApi]] = Field(
        default=UNSET, alias="ConversionTasks"
    )
    """Information about the conversion tasks."""


class DescribeConversionTasksResultDict(TypedDict):
    conversion_tasks: NotRequired[list[ConversionTaskAmazonElasticComputeCloudOperationsApiDict]]
