from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Affinity(str, Enum):
    """The affinity setting for the instance. For more information, see Host affinity in the Amazon EC2 User Guide."""

    DEFAULT = "default"
    HOST = "host"

    __str__ = str.__str__


AffinityOrStr: TypeAlias = Annotated[Affinity | str, open_enum_validator(Affinity)]
