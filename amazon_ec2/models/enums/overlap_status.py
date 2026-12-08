from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverlapStatus(str, Enum):
    """The overlap status of an IPAM resource. The overlap status tells you if the CIDR for a resource overlaps with
    another CIDR in the scope. For more information on overlap statuses, see Monitor CIDR usage by resource in the
    Amazon VPC IPAM User Guide."""

    OVERLAPPING = "overlapping"
    NONOVERLAPPING = "nonoverlapping"
    IGNORED = "ignored"

    __str__ = str.__str__


OverlapStatusOrStr: TypeAlias = Annotated[OverlapStatus | str, open_enum_validator(OverlapStatus)]
