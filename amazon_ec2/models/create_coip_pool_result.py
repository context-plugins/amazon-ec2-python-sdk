from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coip_pool import CoipPool, CoipPoolDict


class CreateCoipPoolResult(SdkBaseModel):
    coip_pool: Optional[CoipPool] = Field(default=UNSET, alias="CoipPool")


class CreateCoipPoolResultDict(TypedDict):
    coip_pool: NotRequired[CoipPoolDict]
