from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.severity_label import SeverityLabelOrStr


class ImageFinding(SdkBaseModel):
    fix_available: Optional[bool] = Field(default=UNSET, alias="FixAvailable")
    """Specifies whether a fix is available for the finding. This value is true when Amazon Inspector reports a full or
    partial fix for the finding."""

    score: Optional[float] = Field(default=UNSET, alias="Score")
    """The Amazon Inspector score for the finding."""

    first_observed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FirstObservedAt")
    """The date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), when Amazon Inspector
    first observed the finding."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), when Amazon Inspector
    last updated the finding."""

    title: Optional[str] = Field(default=UNSET, alias="Title")
    """The title of the finding."""

    paths: Optional[list[str]] = Field(default=UNSET, alias="Paths")
    """The file paths in the AMI that are affected by the finding. Amazon EC2 returns up to 10 file paths for each
    finding."""

    severity_label: Optional[SeverityLabelOrStr] = Field(default=UNSET, alias="SeverityLabel")
    """The severity of the finding. The valid values are the following Amazon Inspector severity levels, which
    correspond to CVSS score ranges: informational - CVSS score of 0. low - CVSS score of 0.1 to 3.9. medium - CVSS
    score of 4.0 to 6.9. high - CVSS score of 7.0 to 8.9. critical - CVSS score of 9.0 to 10.0. For more information,
    see Software package vulnerability severity in the Amazon Inspector User Guide."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the Amazon EBS snapshot of the AMI in which the finding was detected."""


class ImageFindingDict(TypedDict):
    fix_available: NotRequired[bool]
    score: NotRequired[float]
    first_observed_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    title: NotRequired[str]
    paths: NotRequired[list[str]]
    severity_label: NotRequired[SeverityLabelOrStr]
    snapshot_id: NotRequired[str]
