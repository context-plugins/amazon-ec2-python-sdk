from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BootModeAmazonElasticComputeCloudInstancesApi(str, Enum):
    """The boot mode that was specified by the AMI. If the value is uefi-preferred, the AMI supports both UEFI and
    Legacy BIOS. The currentInstanceBootMode parameter is the boot mode that is used to boot the instance at launch or
    start. The operating system contained in the AMI must be configured to support the specified boot mode. For more
    information, see Boot modes in the Amazon EC2 User Guide."""

    LEGACY_BIOS = "legacy-bios"
    UEFI = "uefi"
    UEFI_PREFERRED = "uefi-preferred"

    __str__ = str.__str__


BootModeAmazonElasticComputeCloudInstancesApiOrStr: TypeAlias = Annotated[
    BootModeAmazonElasticComputeCloudInstancesApi | str,
    open_enum_validator(BootModeAmazonElasticComputeCloudInstancesApi),
]
