from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateElasticInferenceAccelerator(SdkBaseModel):
    type_: str = Field(alias="Type")
    """The type of elastic inference accelerator. The possible values are eia1.medium, eia1.large, and eia1.xlarge."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of elastic inference accelerators to attach to the instance."""


class LaunchTemplateElasticInferenceAcceleratorDict(TypedDict):
    type_: str
    count: NotRequired[int]
