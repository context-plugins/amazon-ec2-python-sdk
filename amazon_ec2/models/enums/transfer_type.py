from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransferType(str, Enum):
    """Only for snapshot copies. Indicates whether the snapshot copy was created with a standard or time-based snapshot
    copy operation. Time-based snapshot copy operations complete within the completion duration specified in the
    request. Standard snapshot copy operations are completed on a best-effort basis. standard - The snapshot copy was
    created with a standard snapshot copy operation. time-based - The snapshot copy was created with a time-based
    snapshot copy operation."""

    TIME_BASED = "time-based"
    STANDARD = "standard"

    __str__ = str.__str__


TransferTypeOrStr: TypeAlias = Annotated[TransferType | str, open_enum_validator(TransferType)]
