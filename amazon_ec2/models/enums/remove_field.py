from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemoveField(str, Enum):
    DESTINATION_PORT_RANGE = "destination-port-range"
    SOURCE_PORT_RANGE = "source-port-range"
    PROTOCOL = "protocol"
    DESCRIPTION = "description"

    __str__ = str.__str__


RemoveFieldOrStr: TypeAlias = Annotated[RemoveField | str, open_enum_validator(RemoveField)]
