from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conversion_task import ConversionTask, ConversionTaskDict


class ImportInstanceResult(SdkBaseModel):
    conversion_task: Optional[ConversionTask] = Field(default=UNSET, alias="ConversionTask")


class ImportInstanceResultDict(TypedDict):
    conversion_task: NotRequired[ConversionTaskDict]
