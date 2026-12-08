from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsCardInfo(SdkBaseModel):
    ebs_card_index: Optional[int] = Field(default=UNSET, alias="EbsCardIndex")
    """The index of the EBS card."""

    baseline_bandwidth_in_mbps: Optional[int] = Field(default=UNSET, alias="BaselineBandwidthInMbps")
    """The baseline bandwidth performance for the EBS card, in Mbps."""

    baseline_throughput_in_m_bps: Optional[float] = Field(default=UNSET, alias="BaselineThroughputInMBps")
    """The baseline throughput performance for the EBS card, in MBps."""

    baseline_iops: Optional[int] = Field(default=UNSET, alias="BaselineIops")
    """The baseline IOPS performance for the EBS card."""

    maximum_bandwidth_in_mbps: Optional[int] = Field(default=UNSET, alias="MaximumBandwidthInMbps")
    """The maximum bandwidth performance for the EBS card, in Mbps."""

    maximum_throughput_in_m_bps: Optional[float] = Field(default=UNSET, alias="MaximumThroughputInMBps")
    """The maximum throughput performance for the EBS card, in MBps."""

    maximum_iops: Optional[int] = Field(default=UNSET, alias="MaximumIops")
    """The maximum IOPS performance for the EBS card."""


class EbsCardInfoDict(TypedDict):
    ebs_card_index: NotRequired[int]
    baseline_bandwidth_in_mbps: NotRequired[int]
    baseline_throughput_in_m_bps: NotRequired[float]
    baseline_iops: NotRequired[int]
    maximum_bandwidth_in_mbps: NotRequired[int]
    maximum_throughput_in_m_bps: NotRequired[float]
    maximum_iops: NotRequired[int]
