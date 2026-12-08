from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetConsoleScreenshotResult(SdkBaseModel):
    image_data: Optional[str] = Field(default=UNSET, alias="ImageData")
    """The data that comprises the image."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""


class GetConsoleScreenshotResultDict(TypedDict):
    image_data: NotRequired[str]
    instance_id: NotRequired[str]
