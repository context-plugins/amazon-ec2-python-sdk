from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ElasticGpuSpecificationResponse(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Deprecated. Amazon Elastic Graphics reached end of life on January 8, 2024."""


class ElasticGpuSpecificationResponseDict(TypedDict):
    type_: NotRequired[str]
