from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeVpcEncryptionControl(str, Enum):
    """The encryption mode for the VPC Encryption Control configuration."""

    MONITOR = "monitor"
    ENFORCE = "enforce"

    __str__ = str.__str__


ModeVpcEncryptionControlOrStr: TypeAlias = Annotated[
    ModeVpcEncryptionControl | str, open_enum_validator(ModeVpcEncryptionControl)
]
