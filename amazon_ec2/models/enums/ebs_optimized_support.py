from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EbsOptimizedSupport(str, Enum):
    """Indicates whether the instance type is Amazon EBS-optimized. For more information, see Amazon EBS-optimized
    instances in Amazon EC2 User Guide."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"
    DEFAULT = "default"

    __str__ = str.__str__


EbsOptimizedSupportOrStr: TypeAlias = Annotated[EbsOptimizedSupport | str, open_enum_validator(EbsOptimizedSupport)]
