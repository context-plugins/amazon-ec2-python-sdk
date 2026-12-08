from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatDestinationOptionsResponse(str, Enum):
    """The format for the flow log."""

    PLAIN_TEXT = "plain-text"
    PARQUET = "parquet"

    __str__ = str.__str__


FileFormatDestinationOptionsResponseOrStr: TypeAlias = Annotated[
    FileFormatDestinationOptionsResponse | str, open_enum_validator(FileFormatDestinationOptionsResponse)
]
