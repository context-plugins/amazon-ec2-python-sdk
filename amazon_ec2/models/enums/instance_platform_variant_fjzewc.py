from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstancePlatformVariantFjzewc(str, Enum):
    """The type of operating system for which to reserve capacity."""

    LINUX_UNIX = "Linux/UNIX"
    RED_HAT_ENTERPRISE_LINUX = "Red Hat Enterprise Linux"
    SUSE_LINUX = "SUSE Linux"
    WINDOWS = "Windows"
    WINDOWS_WITH_SQL_SERVER = "Windows with SQL Server"
    WINDOWS_WITH_SQL_SERVER_ENTERPRISE = "Windows with SQL Server Enterprise"
    WINDOWS_WITH_SQL_SERVER_STANDARD = "Windows with SQL Server Standard"
    WINDOWS_WITH_SQL_SERVER_WEB = "Windows with SQL Server Web"
    LINUX_WITH_SQL_SERVER_STANDARD = "Linux with SQL Server Standard"
    LINUX_WITH_SQL_SERVER_WEB = "Linux with SQL Server Web"
    LINUX_WITH_SQL_SERVER_ENTERPRISE = "Linux with SQL Server Enterprise"
    RHEL_WITH_SQL_SERVER_STANDARD = "RHEL with SQL Server Standard"
    RHEL_WITH_SQL_SERVER_ENTERPRISE = "RHEL with SQL Server Enterprise"
    RHEL_WITH_SQL_SERVER_WEB = "RHEL with SQL Server Web"
    RHEL_WITH_HA = "RHEL with HA"
    RHEL_WITH_HA_AND_SQL_SERVER_STANDARD = "RHEL with HA and SQL Server Standard"
    RHEL_WITH_HA_AND_SQL_SERVER_ENTERPRISE = "RHEL with HA and SQL Server Enterprise"
    UBUNTU_PRO = "Ubuntu Pro"

    __str__ = str.__str__


InstancePlatformVariantFjzewcOrStr: TypeAlias = Annotated[
    InstancePlatformVariantFjzewc | str, open_enum_validator(InstancePlatformVariantFjzewc)
]
