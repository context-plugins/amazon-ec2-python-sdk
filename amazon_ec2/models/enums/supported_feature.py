from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedFeature(str, Enum):
    AMD_SEV_SNP = "amd-sev-snp"
    NESTED_VIRTUALIZATION = "nested-virtualization"

    __str__ = str.__str__


SupportedFeatureOrStr: TypeAlias = Annotated[SupportedFeature | str, open_enum_validator(SupportedFeature)]
