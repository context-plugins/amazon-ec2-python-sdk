from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_instances_api import StateAmazonElasticComputeCloudInstancesApiOrStr
from .import_instance_task_details import ImportInstanceTaskDetails, ImportInstanceTaskDetailsDict
from .import_volume_task_details import ImportVolumeTaskDetails, ImportVolumeTaskDetailsDict
from .tag_model import TagModel, TagModelDict


class ConversionTask(SdkBaseModel):
    conversion_task_id: Optional[str] = Field(default=UNSET, alias="ConversionTaskId")
    """The ID of the conversion task."""

    expiration_time: Optional[str] = Field(default=UNSET, alias="ExpirationTime")
    """The time when the task expires. If the upload isn't complete before the expiration time, we automatically cancel
    the task."""

    import_instance: Optional[ImportInstanceTaskDetails] = Field(default=UNSET, alias="ImportInstance")
    import_volume: Optional[ImportVolumeTaskDetails] = Field(default=UNSET, alias="ImportVolume")
    state: Optional[StateAmazonElasticComputeCloudInstancesApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the conversion task."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message related to the conversion task."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the task."""


class ConversionTaskDict(TypedDict):
    conversion_task_id: NotRequired[str]
    expiration_time: NotRequired[str]
    import_instance: NotRequired[ImportInstanceTaskDetailsDict]
    import_volume: NotRequired[ImportVolumeTaskDetailsDict]
    state: NotRequired[StateAmazonElasticComputeCloudInstancesApiOrStr]
    status_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
