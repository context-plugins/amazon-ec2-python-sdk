from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.modification_state_amazon_elastic_compute_cloud_operations_api import (
    ModificationStateAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.original_volume_type import OriginalVolumeTypeOrStr
from .enums.target_volume_type import TargetVolumeTypeOrStr
from .operator_response import OperatorResponse, OperatorResponseDict


class VolumeModification(SdkBaseModel):
    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume."""

    modification_state: Optional[ModificationStateAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="ModificationState"
    )
    """The current modification state."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A status message about the modification progress or failure."""

    target_size: Optional[int] = Field(default=UNSET, alias="TargetSize")
    """The target size of the volume, in GiB."""

    target_iops: Optional[int] = Field(default=UNSET, alias="TargetIops")
    """The target IOPS rate of the volume."""

    target_volume_type: Optional[TargetVolumeTypeOrStr] = Field(default=UNSET, alias="TargetVolumeType")
    """The target EBS volume type of the volume."""

    target_throughput: Optional[int] = Field(default=UNSET, alias="TargetThroughput")
    """The target throughput of the volume, in MiB/s."""

    target_multi_attach_enabled: Optional[bool] = Field(default=UNSET, alias="TargetMultiAttachEnabled")
    """The target setting for Amazon EBS Multi-Attach."""

    original_size: Optional[int] = Field(default=UNSET, alias="OriginalSize")
    """The original size of the volume, in GiB."""

    original_iops: Optional[int] = Field(default=UNSET, alias="OriginalIops")
    """The original IOPS rate of the volume."""

    original_volume_type: Optional[OriginalVolumeTypeOrStr] = Field(default=UNSET, alias="OriginalVolumeType")
    """The original EBS volume type of the volume."""

    original_throughput: Optional[int] = Field(default=UNSET, alias="OriginalThroughput")
    """The original throughput of the volume, in MiB/s."""

    original_multi_attach_enabled: Optional[bool] = Field(default=UNSET, alias="OriginalMultiAttachEnabled")
    """The original setting for Amazon EBS Multi-Attach."""

    progress: Optional[int] = Field(default=UNSET, alias="Progress")
    """The modification progress, from 0 to 100 percent complete."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The modification start time."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The modification completion or failure time."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")


class VolumeModificationDict(TypedDict):
    volume_id: NotRequired[str]
    modification_state: NotRequired[ModificationStateAmazonElasticComputeCloudOperationsApiOrStr]
    status_message: NotRequired[str]
    target_size: NotRequired[int]
    target_iops: NotRequired[int]
    target_volume_type: NotRequired[TargetVolumeTypeOrStr]
    target_throughput: NotRequired[int]
    target_multi_attach_enabled: NotRequired[bool]
    original_size: NotRequired[int]
    original_iops: NotRequired[int]
    original_volume_type: NotRequired[OriginalVolumeTypeOrStr]
    original_throughput: NotRequired[int]
    original_multi_attach_enabled: NotRequired[bool]
    progress: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    operator: NotRequired[OperatorResponseDict]
