from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusNetworkInsightsAccessScopeAnalysis(str, Enum):
    """The status."""

    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

    __str__ = str.__str__


StatusNetworkInsightsAccessScopeAnalysisOrStr: TypeAlias = Annotated[
    StatusNetworkInsightsAccessScopeAnalysis | str, open_enum_validator(StatusNetworkInsightsAccessScopeAnalysis)
]
