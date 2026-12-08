from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFpgaImageResult(SdkBaseModel):
    fpga_image_id: Optional[str] = Field(default=UNSET, alias="FpgaImageId")
    """The FPGA image identifier (AFI ID)."""

    fpga_image_global_id: Optional[str] = Field(default=UNSET, alias="FpgaImageGlobalId")
    """The global FPGA image identifier (AGFI ID)."""


class CreateFpgaImageResultDict(TypedDict):
    fpga_image_id: NotRequired[str]
    fpga_image_global_id: NotRequired[str]
