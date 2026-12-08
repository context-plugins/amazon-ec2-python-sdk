from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterconnectStatus(str, Enum):
    """The status of the high-bandwidth accelerator interconnect. Possible states include: ok the accelerator
    interconnect is healthy. impaired - accelerator interconnect communication is impaired. insufficient-data -
    insufficient data to determine accelerator interconnect status."""

    OK = "ok"
    IMPAIRED = "impaired"
    INSUFFICIENT_DATA = "insufficient-data"

    __str__ = str.__str__


InterconnectStatusOrStr: TypeAlias = Annotated[InterconnectStatus | str, open_enum_validator(InterconnectStatus)]
