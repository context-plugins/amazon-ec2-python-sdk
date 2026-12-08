from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_detail import AdditionalDetail, AdditionalDetailDict
from .analysis_acl_rule import AnalysisAclRule, AnalysisAclRuleDict
from .analysis_component import AnalysisComponent, AnalysisComponentDict
from .analysis_packet_header import AnalysisPacketHeader, AnalysisPacketHeaderDict
from .analysis_route_table_route import AnalysisRouteTableRoute, AnalysisRouteTableRouteDict
from .analysis_security_group_rule import AnalysisSecurityGroupRule, AnalysisSecurityGroupRuleDict
from .analysis_transit_gateway_policy_table_entry import (
    AnalysisTransitGatewayPolicyTableEntry,
    AnalysisTransitGatewayPolicyTableEntryDict,
)
from .explanation import Explanation, ExplanationDict
from .firewall_stateful_rule import FirewallStatefulRule, FirewallStatefulRuleDict
from .firewall_stateless_rule import FirewallStatelessRule, FirewallStatelessRuleDict
from .transit_gateway_route_table_route import TransitGatewayRouteTableRoute, TransitGatewayRouteTableRouteDict


class PathComponent(SdkBaseModel):
    sequence_number: Optional[int] = Field(default=UNSET, alias="SequenceNumber")
    """The sequence number."""

    acl_rule: Optional[AnalysisAclRule] = Field(default=UNSET, alias="AclRule")
    attached_to: Optional[AnalysisComponent] = Field(default=UNSET, alias="AttachedTo")
    component: Optional[AnalysisComponent] = Field(default=UNSET, alias="Component")
    destination_vpc: Optional[AnalysisComponent] = Field(default=UNSET, alias="DestinationVpc")
    outbound_header: Optional[AnalysisPacketHeader] = Field(default=UNSET, alias="OutboundHeader")
    inbound_header: Optional[AnalysisPacketHeader] = Field(default=UNSET, alias="InboundHeader")
    route_table_route: Optional[AnalysisRouteTableRoute] = Field(default=UNSET, alias="RouteTableRoute")
    security_group_rule: Optional[AnalysisSecurityGroupRule] = Field(default=UNSET, alias="SecurityGroupRule")
    source_vpc: Optional[AnalysisComponent] = Field(default=UNSET, alias="SourceVpc")
    subnet: Optional[AnalysisComponent] = Field(default=UNSET, alias="Subnet")
    vpc: Optional[AnalysisComponent] = Field(default=UNSET, alias="Vpc")
    additional_details: Optional[list[AdditionalDetail]] = Field(default=UNSET, alias="AdditionalDetails")
    """The additional details."""

    transit_gateway: Optional[AnalysisComponent] = Field(default=UNSET, alias="TransitGateway")
    transit_gateway_route_table_route: Optional[TransitGatewayRouteTableRoute] = Field(
        default=UNSET, alias="TransitGatewayRouteTableRoute"
    )
    transit_gateway_policy_table_entry: Optional[AnalysisTransitGatewayPolicyTableEntry] = Field(
        default=UNSET, alias="TransitGatewayPolicyTableEntry"
    )
    explanations: Optional[list[Explanation]] = Field(default=UNSET, alias="Explanations")
    """The explanation codes."""

    elastic_load_balancer_listener: Optional[AnalysisComponent] = Field(
        default=UNSET, alias="ElasticLoadBalancerListener"
    )
    firewall_stateless_rule: Optional[FirewallStatelessRule] = Field(default=UNSET, alias="FirewallStatelessRule")
    firewall_stateful_rule: Optional[FirewallStatefulRule] = Field(default=UNSET, alias="FirewallStatefulRule")
    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the VPC endpoint service."""


class PathComponentDict(TypedDict):
    sequence_number: NotRequired[int]
    acl_rule: NotRequired[AnalysisAclRuleDict]
    attached_to: NotRequired[AnalysisComponentDict]
    component: NotRequired[AnalysisComponentDict]
    destination_vpc: NotRequired[AnalysisComponentDict]
    outbound_header: NotRequired[AnalysisPacketHeaderDict]
    inbound_header: NotRequired[AnalysisPacketHeaderDict]
    route_table_route: NotRequired[AnalysisRouteTableRouteDict]
    security_group_rule: NotRequired[AnalysisSecurityGroupRuleDict]
    source_vpc: NotRequired[AnalysisComponentDict]
    subnet: NotRequired[AnalysisComponentDict]
    vpc: NotRequired[AnalysisComponentDict]
    additional_details: NotRequired[list[AdditionalDetailDict]]
    transit_gateway: NotRequired[AnalysisComponentDict]
    transit_gateway_route_table_route: NotRequired[TransitGatewayRouteTableRouteDict]
    transit_gateway_policy_table_entry: NotRequired[AnalysisTransitGatewayPolicyTableEntryDict]
    explanations: NotRequired[list[ExplanationDict]]
    elastic_load_balancer_listener: NotRequired[AnalysisComponentDict]
    firewall_stateless_rule: NotRequired[FirewallStatelessRuleDict]
    firewall_stateful_rule: NotRequired[FirewallStatefulRuleDict]
    service_name: NotRequired[str]
