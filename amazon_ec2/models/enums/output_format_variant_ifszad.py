from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputFormatVariantIfszad(str, Enum):
    """The file format for the exported data. Parquet format is recommended for large datasets and better
    compression."""

    CSV = "csv"
    PARQUET = "parquet"

    __str__ = str.__str__


OutputFormatVariantIfszadOrStr: TypeAlias = Annotated[
    OutputFormatVariantIfszad | str, open_enum_validator(OutputFormatVariantIfszad)
]
