from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricVariantUomtvg(str, Enum):
    """The metric used for the enabled subscription."""

    AGGREGATE_LATENCY = "aggregate-latency"

    __str__ = str.__str__


MetricVariantUomtvgOrStr: TypeAlias = Annotated[MetricVariantUomtvg | str, open_enum_validator(MetricVariantUomtvg)]
