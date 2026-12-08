from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TpmSupport(str, Enum):
    """If the image is configured for NitroTPM support, the value is v2.0. For more information, see NitroTPM in the
    Amazon EC2 User Guide."""

    V2_0 = "v2.0"

    __str__ = str.__str__


TpmSupportOrStr: TypeAlias = Annotated[TpmSupport | str, open_enum_validator(TpmSupport)]
