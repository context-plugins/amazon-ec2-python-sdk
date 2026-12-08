from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateElasticInferenceAcceleratorResponse(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of elastic inference accelerator. The possible values are eia1.medium, eia1.large, and eia1.xlarge."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of elastic inference accelerators to attach to the instance."""


class LaunchTemplateElasticInferenceAcceleratorResponseDict(TypedDict):
    type_: NotRequired[str]
    count: NotRequired[int]
