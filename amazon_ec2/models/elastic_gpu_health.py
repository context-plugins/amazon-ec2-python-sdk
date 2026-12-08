from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_elastic_gpu_health import StatusElasticGpuHealthOrStr


class ElasticGpuHealth(SdkBaseModel):
    status: Optional[StatusElasticGpuHealthOrStr] = Field(default=UNSET, alias="Status")
    """The health status."""


class ElasticGpuHealthDict(TypedDict):
    status: NotRequired[StatusElasticGpuHealthOrStr]
