from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpScopeVariantVbewfq(str, Enum):
    """The IP scope to use for the health check. Valid value: private."""

    PRIVATE = "private"

    __str__ = str.__str__


IpScopeVariantVbewfqOrStr: TypeAlias = Annotated[IpScopeVariantVbewfq | str, open_enum_validator(IpScopeVariantVbewfq)]
