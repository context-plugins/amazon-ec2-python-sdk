from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormat(str, Enum):
    """The format for the flow log. The default is plain-text."""

    PLAIN_TEXT = "plain-text"
    PARQUET = "parquet"

    __str__ = str.__str__


FileFormatOrStr: TypeAlias = Annotated[FileFormat | str, open_enum_validator(FileFormat)]
