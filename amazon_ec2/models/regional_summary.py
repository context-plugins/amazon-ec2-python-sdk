from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionalSummary(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The Amazon Web Services Region."""

    number_of_matched_accounts: Optional[int] = Field(default=UNSET, alias="NumberOfMatchedAccounts")
    """The number of accounts in the Region with the same configuration value for the attribute that is most frequently
    observed."""

    number_of_unmatched_accounts: Optional[int] = Field(default=UNSET, alias="NumberOfUnmatchedAccounts")
    """The number of accounts in the Region with a configuration value different from the most frequently observed value
    for the attribute."""


class RegionalSummaryDict(TypedDict):
    region_name: NotRequired[str]
    number_of_matched_accounts: NotRequired[int]
    number_of_unmatched_accounts: NotRequired[int]
