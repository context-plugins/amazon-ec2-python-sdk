from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .elastic_gpu_health import ElasticGpuHealth, ElasticGpuHealthDict
from .enums.elastic_gpu_state import ElasticGpuStateOrStr
from .tag_model import TagModel, TagModelDict


class ElasticGpus(SdkBaseModel):
    elastic_gpu_id: Optional[str] = Field(default=UNSET, alias="ElasticGpuId")
    """The ID of the Elastic Graphics accelerator."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in the which the Elastic Graphics accelerator resides."""

    elastic_gpu_type: Optional[str] = Field(default=UNSET, alias="ElasticGpuType")
    """The type of Elastic Graphics accelerator."""

    elastic_gpu_health: Optional[ElasticGpuHealth] = Field(default=UNSET, alias="ElasticGpuHealth")
    elastic_gpu_state: Optional[ElasticGpuStateOrStr] = Field(default=UNSET, alias="ElasticGpuState")
    """The state of the Elastic Graphics accelerator."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance to which the Elastic Graphics accelerator is attached."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the Elastic Graphics accelerator."""


class ElasticGpusDict(TypedDict):
    elastic_gpu_id: NotRequired[str]
    availability_zone: NotRequired[str]
    elastic_gpu_type: NotRequired[str]
    elastic_gpu_health: NotRequired[ElasticGpuHealthDict]
    elastic_gpu_state: NotRequired[ElasticGpuStateOrStr]
    instance_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
