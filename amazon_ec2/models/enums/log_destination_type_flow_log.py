from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogDestinationTypeFlowLog(str, Enum):
    """The type of destination for the flow log data."""

    CLOUD_WATCH_LOGS = "cloud-watch-logs"
    S3 = "s3"
    KINESIS_DATA_FIREHOSE = "kinesis-data-firehose"

    __str__ = str.__str__


LogDestinationTypeFlowLogOrStr: TypeAlias = Annotated[
    LogDestinationTypeFlowLog | str, open_enum_validator(LogDestinationTypeFlowLog)
]
