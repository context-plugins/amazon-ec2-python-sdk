from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElasticGpuAssociation(SdkBaseModel):
    elastic_gpu_id: Optional[str] = Field(default=UNSET, alias="ElasticGpuId")
    """The ID of the Elastic Graphics accelerator."""

    elastic_gpu_association_id: Optional[str] = Field(default=UNSET, alias="ElasticGpuAssociationId")
    """The ID of the association."""

    elastic_gpu_association_state: Optional[str] = Field(default=UNSET, alias="ElasticGpuAssociationState")
    """The state of the association between the instance and the Elastic Graphics accelerator."""

    elastic_gpu_association_time: Optional[str] = Field(default=UNSET, alias="ElasticGpuAssociationTime")
    """The time the Elastic Graphics accelerator was associated with the instance."""


class ElasticGpuAssociationDict(TypedDict):
    elastic_gpu_id: NotRequired[str]
    elastic_gpu_association_id: NotRequired[str]
    elastic_gpu_association_state: NotRequired[str]
    elastic_gpu_association_time: NotRequired[str]
