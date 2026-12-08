from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressTransferStatus(str, Enum):
    """The Elastic IP address transfer status."""

    PENDING = "pending"
    DISABLED = "disabled"
    ACCEPTED = "accepted"

    __str__ = str.__str__


AddressTransferStatusOrStr: TypeAlias = Annotated[
    AddressTransferStatus | str, open_enum_validator(AddressTransferStatus)
]
