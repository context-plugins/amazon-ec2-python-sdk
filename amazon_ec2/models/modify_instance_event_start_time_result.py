from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_status_event_amazon_elastic_compute_cloud_operations_api import (
    InstanceStatusEventAmazonElasticComputeCloudOperationsApi,
    InstanceStatusEventAmazonElasticComputeCloudOperationsApiDict,
)


class ModifyInstanceEventStartTimeResult(SdkBaseModel):
    event: Optional[InstanceStatusEventAmazonElasticComputeCloudOperationsApi] = Field(default=UNSET, alias="Event")


class ModifyInstanceEventStartTimeResultDict(TypedDict):
    event: NotRequired[InstanceStatusEventAmazonElasticComputeCloudOperationsApiDict]
