from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ElasticGpuSpecification(SdkBaseModel):
    type_: str = Field(alias="Type")
    """The type of Elastic Graphics accelerator."""


class ElasticGpuSpecificationDict(TypedDict):
    type_: str
