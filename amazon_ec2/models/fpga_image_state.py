from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_fpga_image_api import CodeAmazonElasticComputeCloudFpgaImageApiOrStr


class FpgaImageState(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudFpgaImageApiOrStr] = Field(default=UNSET, alias="Code")
    """The state. The following are the possible values: pending - AFI bitstream generation is in progress. available -
    The AFI is available for use. failed - AFI bitstream generation failed. unavailable - The AFI is no longer available
    for use."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """If the state is failed, this is the error message."""


class FpgaImageStateDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudFpgaImageApiOrStr]
    message: NotRequired[str]
