from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_vgw_telemetry import StatusVgwTelemetryOrStr


class VgwTelemetry(SdkBaseModel):
    accepted_route_count: Optional[int] = Field(default=UNSET, alias="AcceptedRouteCount")
    """The number of accepted routes."""

    last_status_change: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastStatusChange")
    """The date and time of the last change in status. This field is updated when changes in IKE (Phase 1), IPSec (Phase
    2), or BGP status are detected."""

    outside_ip_address: Optional[str] = Field(default=UNSET, alias="OutsideIpAddress")
    """The Internet-routable IP address of the virtual private gateway's outside interface."""

    status: Optional[StatusVgwTelemetryOrStr] = Field(default=UNSET, alias="Status")
    """The status of the VPN tunnel."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """If an error occurs, a description of the error."""

    certificate_arn: Optional[str] = Field(default=UNSET, alias="CertificateArn")
    """The Amazon Resource Name (ARN) of the VPN tunnel endpoint certificate."""


class VgwTelemetryDict(TypedDict):
    accepted_route_count: NotRequired[int]
    last_status_change: NotRequired[RFC3339DateTime]
    outside_ip_address: NotRequired[str]
    status: NotRequired[StatusVgwTelemetryOrStr]
    status_message: NotRequired[str]
    certificate_arn: NotRequired[str]
