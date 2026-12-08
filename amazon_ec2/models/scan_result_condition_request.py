from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.maximum_severity_label import MaximumSeverityLabelOrStr


class ScanResultConditionRequest(SdkBaseModel):
    max_days_since_last_finding_scan: Optional[int] = Field(default=UNSET, alias="MaxDaysSinceLastFindingScan")
    """The maximum number of days that have elapsed since Amazon Inspector last scanned the AMI. For example, a value of
    7 allows AMIs that were scanned within the last 7 days. AMIs that Amazon Inspector has not scanned are not allowed.
    Constraints: Minimum value of 0. Maximum value of 2147483647."""

    maximum_severity_label: Optional[MaximumSeverityLabelOrStr] = Field(default=UNSET, alias="MaximumSeverityLabel")
    """The maximum severity that an AMI's Amazon Inspector findings can have for the AMI to be allowed. Findings count
    whether or not a fix is available. For example, a value of medium allows AMIs whose highest severity is
    informational, low, or medium. The valid values are the following Amazon Inspector severity levels, which correspond
    to CVSS score ranges: informational - CVSS score of 0. low - CVSS score of 0.1 to 3.9. medium - CVSS score of 4.0 to
    6.9. high - CVSS score of 7.0 to 8.9. critical - CVSS score of 9.0 to 10.0. For more information, see Software
    package vulnerability severity in the A"""

    max_days_since_informational_fix_available: Optional[int] = Field(
        default=UNSET, alias="MaxDaysSinceInformationalFixAvailable"
    )
    """The maximum number of days since Amazon Inspector reported a fix as available for an informational severity
    finding on the AMI. For example, a value of 7 does not allow an AMI if Amazon Inspector reported such a fix more
    than 7 days ago. A scanned AMI that has no informational severity finding with a fix available meets this limit.
    AMIs that Amazon Inspector has not scanned are not allowed. Constraints: Minimum value of 0. Maximum value of
    2147483647."""

    max_days_since_low_fix_available: Optional[int] = Field(default=UNSET, alias="MaxDaysSinceLowFixAvailable")
    """The maximum number of days since Amazon Inspector reported a fix as available for a low severity finding on the
    AMI. For example, a value of 7 does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago. A
    scanned AMI that has no low severity finding with a fix available meets this limit. AMIs that Amazon Inspector has
    not scanned are not allowed. Constraints: Minimum value of 0. Maximum value of 2147483647."""

    max_days_since_medium_fix_available: Optional[int] = Field(default=UNSET, alias="MaxDaysSinceMediumFixAvailable")
    """The maximum number of days since Amazon Inspector reported a fix as available for a medium severity finding on
    the AMI. For example, a value of 7 does not allow an AMI if Amazon Inspector reported such a fix more than 7 days
    ago. A scanned AMI that has no medium severity finding with a fix available meets this limit. AMIs that Amazon
    Inspector has not scanned are not allowed. Constraints: Minimum value of 0. Maximum value of 2147483647."""

    max_days_since_high_fix_available: Optional[int] = Field(default=UNSET, alias="MaxDaysSinceHighFixAvailable")
    """The maximum number of days since Amazon Inspector reported a fix as available for a high severity finding on the
    AMI. For example, a value of 7 does not allow an AMI if Amazon Inspector reported such a fix more than 7 days ago. A
    scanned AMI that has no high severity finding with a fix available meets this limit. AMIs that Amazon Inspector has
    not scanned are not allowed. Constraints: Minimum value of 0. Maximum value of 2147483647."""

    max_days_since_critical_fix_available: Optional[int] = Field(
        default=UNSET, alias="MaxDaysSinceCriticalFixAvailable"
    )
    """The maximum number of days since Amazon Inspector reported a fix as available for a critical severity finding on
    the AMI. For example, a value of 7 does not allow an AMI if Amazon Inspector reported such a fix more than 7 days
    ago. A scanned AMI that has no critical severity finding with a fix available meets this limit. AMIs that Amazon
    Inspector has not scanned are not allowed. Constraints: Minimum value of 0. Maximum value of 2147483647."""


class ScanResultConditionRequestDict(TypedDict):
    max_days_since_last_finding_scan: NotRequired[int]
    maximum_severity_label: NotRequired[MaximumSeverityLabelOrStr]
    max_days_since_informational_fix_available: NotRequired[int]
    max_days_since_low_fix_available: NotRequired[int]
    max_days_since_medium_fix_available: NotRequired[int]
    max_days_since_high_fix_available: NotRequired[int]
    max_days_since_critical_fix_available: NotRequired[int]
