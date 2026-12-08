from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeVerifiedAccessLogDeliveryStatus(str, Enum):
    """The status code."""

    SUCCESS = "success"
    FAILED = "failed"

    __str__ = str.__str__


CodeVerifiedAccessLogDeliveryStatusOrStr: TypeAlias = Annotated[
    CodeVerifiedAccessLogDeliveryStatus | str, open_enum_validator(CodeVerifiedAccessLogDeliveryStatus)
]
