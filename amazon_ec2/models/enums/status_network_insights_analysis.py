from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusNetworkInsightsAnalysis(str, Enum):
    """The status of the network insights analysis."""

    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

    __str__ = str.__str__


StatusNetworkInsightsAnalysisOrStr: TypeAlias = Annotated[
    StatusNetworkInsightsAnalysis | str, open_enum_validator(StatusNetworkInsightsAnalysis)
]
