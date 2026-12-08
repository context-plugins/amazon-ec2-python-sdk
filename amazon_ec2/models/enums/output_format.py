from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormat(str, Enum):
    """The file format of the exported data."""

    CSV = "csv"
    PARQUET = "parquet"

    __str__ = str.__str__


OutputFormatOrStr: TypeAlias = Annotated[OutputFormat | str, open_enum_validator(OutputFormat)]
