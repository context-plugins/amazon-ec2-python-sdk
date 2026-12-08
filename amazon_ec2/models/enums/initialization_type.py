from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InitializationType(str, Enum):
    """The method used for volume initialization. Possible values include: default - Volume initialized using the
    default volume initialization rate or fast snapshot restore. provisioned-rate - Volume initialized using an Amazon
    EBS Provisioned Rate for Volume Initialization. volume-copy - Volume copy initialized at the rate for volume
    copies."""

    DEFAULT = "default"
    PROVISIONED_RATE = "provisioned-rate"
    VOLUME_COPY = "volume-copy"

    __str__ = str.__str__


InitializationTypeOrStr: TypeAlias = Annotated[InitializationType | str, open_enum_validator(InitializationType)]
