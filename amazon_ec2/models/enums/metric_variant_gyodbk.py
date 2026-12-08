from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricVariantGyodbk(str, Enum):
    """The metric used for the disabled subscription."""

    AGGREGATE_LATENCY = "aggregate-latency"

    __str__ = str.__str__


MetricVariantGyodbkOrStr: TypeAlias = Annotated[MetricVariantGyodbk | str, open_enum_validator(MetricVariantGyodbk)]
