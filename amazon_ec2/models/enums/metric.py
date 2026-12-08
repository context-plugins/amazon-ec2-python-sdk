from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Metric(str, Enum):
    """The metric used for the subscription."""

    AGGREGATE_LATENCY = "aggregate-latency"

    __str__ = str.__str__


MetricOrStr: TypeAlias = Annotated[Metric | str, open_enum_validator(Metric)]
