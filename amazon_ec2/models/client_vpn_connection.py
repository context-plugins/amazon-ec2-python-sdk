from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_connection_status import ClientVpnConnectionStatus, ClientVpnConnectionStatusDict


class ClientVpnConnection(SdkBaseModel):
    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint to which the client is connected."""

    timestamp: Optional[str] = Field(default=UNSET, alias="Timestamp")
    """The current date and time."""

    connection_id: Optional[str] = Field(default=UNSET, alias="ConnectionId")
    """The ID of the client connection."""

    username: Optional[str] = Field(default=UNSET, alias="Username")
    """The username of the client who established the client connection. This information is only provided if Active
    Directory client authentication is used."""

    connection_established_time: Optional[str] = Field(default=UNSET, alias="ConnectionEstablishedTime")
    """The date and time the client connection was established."""

    ingress_bytes: Optional[str] = Field(default=UNSET, alias="IngressBytes")
    """The number of bytes sent by the client."""

    egress_bytes: Optional[str] = Field(default=UNSET, alias="EgressBytes")
    """The number of bytes received by the client."""

    ingress_packets: Optional[str] = Field(default=UNSET, alias="IngressPackets")
    """The number of packets sent by the client."""

    egress_packets: Optional[str] = Field(default=UNSET, alias="EgressPackets")
    """The number of packets received by the client."""

    client_ip: Optional[str] = Field(default=UNSET, alias="ClientIp")
    """The IP address of the client."""

    client_ipv6_address: Optional[str] = Field(default=UNSET, alias="ClientIpv6Address")
    """The IPv6 address assigned to the client connection when using a dual-stack Client VPN endpoint. This field is
    only populated when the endpoint is configured for dual-stack addressing, and the client is using IPv6 for
    connectivity."""

    common_name: Optional[str] = Field(default=UNSET, alias="CommonName")
    """The common name associated with the client. This is either the name of the client certificate, or the Active
    Directory user name."""

    status: Optional[ClientVpnConnectionStatus] = Field(default=UNSET, alias="Status")
    connection_end_time: Optional[str] = Field(default=UNSET, alias="ConnectionEndTime")
    """The date and time the client connection was terminated."""

    posture_compliance_statuses: Optional[list[str]] = Field(default=UNSET, alias="PostureComplianceStatuses")
    """The statuses returned by the client connect handler for posture compliance, if applicable."""

    authorization_policy_last_evaluated_time: Optional[str] = Field(
        default=UNSET, alias="AuthorizationPolicyLastEvaluatedTime"
    )
    """The date and time the authorization policy was last evaluated for the client connection, if applicable."""


class ClientVpnConnectionDict(TypedDict):
    client_vpn_endpoint_id: NotRequired[str]
    timestamp: NotRequired[str]
    connection_id: NotRequired[str]
    username: NotRequired[str]
    connection_established_time: NotRequired[str]
    ingress_bytes: NotRequired[str]
    egress_bytes: NotRequired[str]
    ingress_packets: NotRequired[str]
    egress_packets: NotRequired[str]
    client_ip: NotRequired[str]
    client_ipv6_address: NotRequired[str]
    common_name: NotRequired[str]
    status: NotRequired[ClientVpnConnectionStatusDict]
    connection_end_time: NotRequired[str]
    posture_compliance_statuses: NotRequired[list[str]]
    authorization_policy_last_evaluated_time: NotRequired[str]
