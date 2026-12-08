from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IngestionStatus(str, Enum):
    """The current data ingestion status. Initial ingestion may take several hours after enabling Capacity Manager."""

    INITIAL_INGESTION_IN_PROGRESS = "initial-ingestion-in-progress"
    INGESTION_COMPLETE = "ingestion-complete"
    INGESTION_FAILED = "ingestion-failed"

    __str__ = str.__str__


IngestionStatusOrStr: TypeAlias = Annotated[IngestionStatus | str, open_enum_validator(IngestionStatus)]
