from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fpga_image_attribute import FpgaImageAttribute, FpgaImageAttributeDict


class DescribeFpgaImageAttributeResult(SdkBaseModel):
    fpga_image_attribute: Optional[FpgaImageAttribute] = Field(default=UNSET, alias="FpgaImageAttribute")


class DescribeFpgaImageAttributeResultDict(TypedDict):
    fpga_image_attribute: NotRequired[FpgaImageAttributeDict]
