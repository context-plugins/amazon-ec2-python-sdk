from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ArchitectureVariantDryvnq(str, Enum):
    """The architecture of the AMI. Default: For Amazon EBS-backed AMIs, i386. For instance store-backed AMIs, the
    architecture specified in the manifest file."""

    I386 = "i386"
    X86_64 = "x86_64"
    ARM64 = "arm64"
    X86_64_MAC = "x86_64_mac"
    ARM64_MAC = "arm64_mac"

    __str__ = str.__str__


ArchitectureVariantDryvnqOrStr: TypeAlias = Annotated[
    ArchitectureVariantDryvnq | str, open_enum_validator(ArchitectureVariantDryvnq)
]
