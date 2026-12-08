from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FlexibleEnaQueuesSupport(str, Enum):
    """Indicates whether changing the number of ENA queues is supported."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"

    __str__ = str.__str__


FlexibleEnaQueuesSupportOrStr: TypeAlias = Annotated[
    FlexibleEnaQueuesSupport | str, open_enum_validator(FlexibleEnaQueuesSupport)
]
