from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformInstance(str, Enum):
    """The platform. This value is windows for Windows instances; otherwise, it is empty."""

    WINDOWS = "Windows"

    __str__ = str.__str__


PlatformInstanceOrStr: TypeAlias = Annotated[PlatformInstance | str, open_enum_validator(PlatformInstance)]
