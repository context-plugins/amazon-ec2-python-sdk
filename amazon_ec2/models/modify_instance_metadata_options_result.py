from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_metadata_options_response_amazon_elastic_compute_cloud_operations_api import (
    InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApi,
    InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApiDict,
)


class ModifyInstanceMetadataOptionsResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_metadata_options: Optional[InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="InstanceMetadataOptions"
    )


class ModifyInstanceMetadataOptionsResultDict(TypedDict):
    instance_id: NotRequired[str]
    instance_metadata_options: NotRequired[InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApiDict]
