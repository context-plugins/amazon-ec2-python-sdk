from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BurstablePerformance(str, Enum):
    """Indicates whether burstable performance T instance types are included, excluded, or required. For more
    information, see Burstable performance instances. To include burstable performance instance types, specify included.
    To require only burstable performance instance types, specify required. To exclude burstable performance instance
    types, specify excluded. Default: excluded"""

    INCLUDED = "included"
    REQUIRED = "required"
    EXCLUDED = "excluded"

    __str__ = str.__str__


BurstablePerformanceOrStr: TypeAlias = Annotated[BurstablePerformance | str, open_enum_validator(BurstablePerformance)]
