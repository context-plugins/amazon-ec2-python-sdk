from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BootModeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The boot mode of the virtual machine."""

    LEGACY_BIOS = "legacy-bios"
    UEFI = "uefi"
    UEFI_PREFERRED = "uefi-preferred"

    __str__ = str.__str__


BootModeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    BootModeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(BootModeAmazonElasticComputeCloudOperationsApi),
]
