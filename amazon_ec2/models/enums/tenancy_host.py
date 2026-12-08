from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyHost(str, Enum):
    """The tenancy for the instance. For T3 instances, you must launch the instance on a Dedicated Host to use a tenancy
    of host. You can't change the tenancy from host to dedicated or default. Attempting to make one of these unsupported
    tenancy changes results in an InvalidRequest error code."""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


TenancyHostOrStr: TypeAlias = Annotated[TenancyHost | str, open_enum_validator(TenancyHost)]
