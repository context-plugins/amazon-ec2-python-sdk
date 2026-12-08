from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsOptimizedInfo(SdkBaseModel):
    baseline_bandwidth_in_mbps: Optional[int] = Field(default=UNSET, alias="BaselineBandwidthInMbps")
    """The baseline bandwidth performance for an EBS-optimized instance type, in Mbps."""

    baseline_throughput_in_m_bps: Optional[float] = Field(default=UNSET, alias="BaselineThroughputInMBps")
    """The baseline throughput performance for an EBS-optimized instance type, in MB/s."""

    baseline_iops: Optional[int] = Field(default=UNSET, alias="BaselineIops")
    """The baseline input/output storage operations per seconds for an EBS-optimized instance type."""

    maximum_bandwidth_in_mbps: Optional[int] = Field(default=UNSET, alias="MaximumBandwidthInMbps")
    """The maximum bandwidth performance for an EBS-optimized instance type, in Mbps."""

    maximum_throughput_in_m_bps: Optional[float] = Field(default=UNSET, alias="MaximumThroughputInMBps")
    """The maximum throughput performance for an EBS-optimized instance type, in MB/s."""

    maximum_iops: Optional[int] = Field(default=UNSET, alias="MaximumIops")
    """The maximum input/output storage operations per second for an EBS-optimized instance type."""


class EbsOptimizedInfoDict(TypedDict):
    baseline_bandwidth_in_mbps: NotRequired[int]
    baseline_throughput_in_m_bps: NotRequired[float]
    baseline_iops: NotRequired[int]
    maximum_bandwidth_in_mbps: NotRequired[int]
    maximum_throughput_in_m_bps: NotRequired[float]
    maximum_iops: NotRequired[int]
