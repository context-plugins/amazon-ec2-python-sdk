from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElasticInferenceAccelerator(SdkBaseModel):
    type_: str = Field(alias="Type")
    """The type of elastic inference accelerator. The possible values are eia1.medium, eia1.large, eia1.xlarge,
    eia2.medium, eia2.large, and eia2.xlarge."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of elastic inference accelerators to attach to the instance. Default: 1"""


class ElasticInferenceAcceleratorDict(TypedDict):
    type_: str
    count: NotRequired[int]
