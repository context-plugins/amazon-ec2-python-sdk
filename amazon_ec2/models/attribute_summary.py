from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .regional_summary import RegionalSummary, RegionalSummaryDict


class AttributeSummary(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the attribute."""

    most_frequent_value: Optional[str] = Field(default=UNSET, alias="MostFrequentValue")
    """The configuration value that is most frequently observed for the attribute."""

    number_of_matched_accounts: Optional[int] = Field(default=UNSET, alias="NumberOfMatchedAccounts")
    """The number of accounts with the same configuration value for the attribute that is most frequently observed."""

    number_of_unmatched_accounts: Optional[int] = Field(default=UNSET, alias="NumberOfUnmatchedAccounts")
    """The number of accounts with a configuration value different from the most frequently observed value for the
    attribute."""

    regional_summaries: Optional[list[RegionalSummary]] = Field(default=UNSET, alias="RegionalSummaries")
    """The summary report for each Region for the attribute."""


class AttributeSummaryDict(TypedDict):
    attribute_name: NotRequired[str]
    most_frequent_value: NotRequired[str]
    number_of_matched_accounts: NotRequired[int]
    number_of_unmatched_accounts: NotRequired[int]
    regional_summaries: NotRequired[list[RegionalSummaryDict]]
