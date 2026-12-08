from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentLimitType(str, Enum):
    """Indicates whether the instance type features a shared or dedicated Amazon EBS volume attachment limit. For more
    information, see Amazon EBS volume limits for Amazon EC2 instances in the Amazon EC2 User Guide."""

    SHARED = "shared"
    DEDICATED = "dedicated"

    __str__ = str.__str__


AttachmentLimitTypeOrStr: TypeAlias = Annotated[AttachmentLimitType | str, open_enum_validator(AttachmentLimitType)]
