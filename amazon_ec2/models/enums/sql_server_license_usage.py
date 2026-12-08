from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SqlServerLicenseUsage(str, Enum):
    """The license type for the SQL Server license. Valid values include: full - The SQL Server High Availability
    instance is using a full SQL Server license. waived - The SQL Server High Availability instance is waived from the
    SQL Server license."""

    FULL = "full"
    WAIVED = "waived"

    __str__ = str.__str__


SqlServerLicenseUsageOrStr: TypeAlias = Annotated[
    SqlServerLicenseUsage | str, open_enum_validator(SqlServerLicenseUsage)
]
