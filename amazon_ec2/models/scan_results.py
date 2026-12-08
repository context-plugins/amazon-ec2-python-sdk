from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.highest_finding_severity_label import HighestFindingSeverityLabelOrStr


class ScanResults(SdkBaseModel):
    highest_finding_severity_label: Optional[HighestFindingSeverityLabelOrStr] = Field(
        default=UNSET, alias="HighestFindingSeverityLabel"
    )
    """The highest severity among the AMI's Amazon Inspector findings, whether or not a fix is available. The valid
    values are the following Amazon Inspector severity levels, which correspond to CVSS score ranges: informational -
    CVSS score of 0. low - CVSS score of 0.1 to 3.9. medium - CVSS score of 4.0 to 6.9. high - CVSS score of 7.0 to 8.9.
    critical - CVSS score of 9.0 to 10.0. For more information, see Software package vulnerability severity in the
    Amazon Inspector User Guide. This value is present only if the AMI has at least one finding."""

    finding_scan_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FindingScanDate")
    """The date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), of the most recent
    Amazon Inspector scan of the AMI."""

    informational_fix_available_since: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="InformationalFixAvailableSince"
    )
    """The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which
    Amazon Inspector reported a fix as available for an informational severity finding on the AMI. This value is present
    only if the AMI has at least one informational severity finding with a fix available. Amazon Inspector recomputes
    this value on each scan."""

    low_fix_available_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LowFixAvailableSince")
    """The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which
    Amazon Inspector reported a fix as available for a low severity finding on the AMI. This value is present only if
    the AMI has at least one low severity finding with a fix available. Amazon Inspector recomputes this value on each
    scan."""

    medium_fix_available_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="MediumFixAvailableSince")
    """The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which
    Amazon Inspector reported a fix as available for a medium severity finding on the AMI. This value is present only if
    the AMI has at least one medium severity finding with a fix available. Amazon Inspector recomputes this value on
    each scan."""

    high_fix_available_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="HighFixAvailableSince")
    """The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which
    Amazon Inspector reported a fix as available for a high severity finding on the AMI. This value is present only if
    the AMI has at least one high severity finding with a fix available. Amazon Inspector recomputes this value on each
    scan."""

    critical_fix_available_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CriticalFixAvailableSince")
    """The earliest date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), at which
    Amazon Inspector reported a fix as available for a critical severity finding on the AMI. This value is present only
    if the AMI has at least one critical severity finding with a fix available. Amazon Inspector recomputes this value
    on each scan."""


class ScanResultsDict(TypedDict):
    highest_finding_severity_label: NotRequired[HighestFindingSeverityLabelOrStr]
    finding_scan_date: NotRequired[RFC3339DateTime]
    informational_fix_available_since: NotRequired[RFC3339DateTime]
    low_fix_available_since: NotRequired[RFC3339DateTime]
    medium_fix_available_since: NotRequired[RFC3339DateTime]
    high_fix_available_since: NotRequired[RFC3339DateTime]
    critical_fix_available_since: NotRequired[RFC3339DateTime]
