from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionSupportEbsInfo(str, Enum):
    """Indicates whether Amazon EBS encryption is supported."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"

    __str__ = str.__str__


EncryptionSupportEbsInfoOrStr: TypeAlias = Annotated[
    EncryptionSupportEbsInfo | str, open_enum_validator(EncryptionSupportEbsInfo)
]
