from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudFpgaImageApi(str, Enum):
    """The state. The following are the possible values: pending - AFI bitstream generation is in progress. available -
    The AFI is available for use. failed - AFI bitstream generation failed. unavailable - The AFI is no longer available
    for use."""

    PENDING = "pending"
    FAILED = "failed"
    AVAILABLE = "available"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudFpgaImageApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudFpgaImageApi | str, open_enum_validator(CodeAmazonElasticComputeCloudFpgaImageApi)
]
