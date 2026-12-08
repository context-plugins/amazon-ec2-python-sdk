from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AmdSevSnp(str, Enum):
    """Indicates whether the instance is enabled for AMD SEV-SNP. For more information, see AMD SEV-SNP."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AmdSevSnpOrStr: TypeAlias = Annotated[AmdSevSnp | str, open_enum_validator(AmdSevSnp)]
