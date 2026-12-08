from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AcceleratorType(str, Enum):
    GPU = "gpu"
    FPGA = "fpga"
    INFERENCE = "inference"
    MEDIA = "media"

    __str__ = str.__str__


AcceleratorTypeOrStr: TypeAlias = Annotated[AcceleratorType | str, open_enum_validator(AcceleratorType)]
