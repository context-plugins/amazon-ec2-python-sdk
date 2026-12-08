from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HaStatus(str, Enum):
    """The SQL Server High Availability status of the instance. Valid values are: processing - The SQL Server High
    Availability status for the SQL Server High Availability instance is being updated. active - The SQL Server High
    Availability instance is an active node in an SQL Server High Availability cluster. standby - The SQL Server High
    Availability instance is a standby failover node in an SQL Server High Availability cluster. invalid - An error
    occurred due to misconfigured permissions, or unable to dertemine SQL Server High Availability status for the SQL
    Server High Availability instance."""

    PROCESSING = "processing"
    ACTIVE = "active"
    STANDBY = "standby"
    INVALID = "invalid"

    __str__ = str.__str__


HaStatusOrStr: TypeAlias = Annotated[HaStatus | str, open_enum_validator(HaStatus)]
