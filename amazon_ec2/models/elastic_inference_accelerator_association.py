from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ElasticInferenceAcceleratorAssociation(SdkBaseModel):
    elastic_inference_accelerator_arn: Optional[str] = Field(default=UNSET, alias="ElasticInferenceAcceleratorArn")
    """The Amazon Resource Name (ARN) of the elastic inference accelerator."""

    elastic_inference_accelerator_association_id: Optional[str] = Field(
        default=UNSET, alias="ElasticInferenceAcceleratorAssociationId"
    )
    """The ID of the association."""

    elastic_inference_accelerator_association_state: Optional[str] = Field(
        default=UNSET, alias="ElasticInferenceAcceleratorAssociationState"
    )
    """The state of the elastic inference accelerator."""

    elastic_inference_accelerator_association_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ElasticInferenceAcceleratorAssociationTime"
    )
    """The time at which the elastic inference accelerator is associated with an instance."""


class ElasticInferenceAcceleratorAssociationDict(TypedDict):
    elastic_inference_accelerator_arn: NotRequired[str]
    elastic_inference_accelerator_association_id: NotRequired[str]
    elastic_inference_accelerator_association_state: NotRequired[str]
    elastic_inference_accelerator_association_time: NotRequired[RFC3339DateTime]
