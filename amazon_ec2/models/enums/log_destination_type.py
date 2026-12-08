from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogDestinationType(str, Enum):
    """The type of destination for the flow log data. Default: cloud-watch-logs"""

    CLOUD_WATCH_LOGS = "cloud-watch-logs"
    S3 = "s3"
    KINESIS_DATA_FIREHOSE = "kinesis-data-firehose"

    __str__ = str.__str__


LogDestinationTypeOrStr: TypeAlias = Annotated[LogDestinationType | str, open_enum_validator(LogDestinationType)]
