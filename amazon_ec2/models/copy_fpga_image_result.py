from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CopyFpgaImageResult(SdkBaseModel):
    fpga_image_id: Optional[str] = Field(default=UNSET, alias="FpgaImageId")
    """The ID of the new AFI."""


class CopyFpgaImageResultDict(TypedDict):
    fpga_image_id: NotRequired[str]
