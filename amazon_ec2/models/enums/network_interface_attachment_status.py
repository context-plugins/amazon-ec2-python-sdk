from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkInterfaceAttachmentStatus(str, Enum):
    """For elastic network interfaces, this is the status of whether or not the elastic network interface is
    attached."""

    AVAILABLE = "available"
    IN_USE = "in-use"

    __str__ = str.__str__


NetworkInterfaceAttachmentStatusOrStr: TypeAlias = Annotated[
    NetworkInterfaceAttachmentStatus | str, open_enum_validator(NetworkInterfaceAttachmentStatus)
]
