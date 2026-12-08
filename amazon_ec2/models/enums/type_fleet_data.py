from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeFleetData(str, Enum):
    """The type of request. Indicates whether the EC2 Fleet only requests the target capacity, or also attempts to
    maintain it. If you request a certain target capacity, EC2 Fleet only places the required requests; it does not
    attempt to replenish instances if capacity is diminished, and it does not submit requests in alternative capacity
    pools if capacity is unavailable. To maintain a certain target capacity, EC2 Fleet places the required requests to
    meet this target capacity. It also automatically replenishes any interrupted Spot Instances. Default: maintain."""

    REQUEST = "request"
    MAINTAIN = "maintain"
    INSTANT = "instant"

    __str__ = str.__str__


TypeFleetDataOrStr: TypeAlias = Annotated[TypeFleetData | str, open_enum_validator(TypeFleetData)]
