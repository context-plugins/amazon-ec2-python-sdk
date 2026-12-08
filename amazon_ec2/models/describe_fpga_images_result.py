from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fpga_image import FpgaImage, FpgaImageDict


class DescribeFpgaImagesResult(SdkBaseModel):
    fpga_images: Optional[list[FpgaImage]] = Field(default=UNSET, alias="FpgaImages")
    """Information about the FPGA images."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeFpgaImagesResultDict(TypedDict):
    fpga_images: NotRequired[list[FpgaImageDict]]
    next_token: NotRequired[str]
