from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiskImageFormatAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The format for the exported image."""

    VMDK = "VMDK"
    RAW = "RAW"
    VHD = "VHD"

    __str__ = str.__str__


DiskImageFormatAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    DiskImageFormatAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(DiskImageFormatAmazonElasticComputeCloudOperationsApi),
]
