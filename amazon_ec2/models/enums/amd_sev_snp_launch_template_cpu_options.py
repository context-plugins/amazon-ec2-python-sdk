from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AmdSevSnpLaunchTemplateCpuOptions(str, Enum):
    """Indicates whether the instance is enabled for AMD SEV-SNP. For more information, see AMD SEV-SNP for Amazon EC2
    instances."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AmdSevSnpLaunchTemplateCpuOptionsOrStr: TypeAlias = Annotated[
    AmdSevSnpLaunchTemplateCpuOptions | str, open_enum_validator(AmdSevSnpLaunchTemplateCpuOptions)
]
