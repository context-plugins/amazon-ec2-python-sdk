from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_acl_rule import AnalysisAclRule, AnalysisAclRuleDict
from .analysis_component import AnalysisComponent, AnalysisComponentDict
from .analysis_load_balancer_listener import AnalysisLoadBalancerListener, AnalysisLoadBalancerListenerDict
from .analysis_load_balancer_target import AnalysisLoadBalancerTarget, AnalysisLoadBalancerTargetDict
from .analysis_route_table_route import AnalysisRouteTableRoute, AnalysisRouteTableRouteDict
from .analysis_security_group_rule import AnalysisSecurityGroupRule, AnalysisSecurityGroupRuleDict
from .analysis_transit_gateway_policy_table_entry import (
    AnalysisTransitGatewayPolicyTableEntry,
    AnalysisTransitGatewayPolicyTableEntryDict,
)
from .firewall_stateful_rule import FirewallStatefulRule, FirewallStatefulRuleDict
from .firewall_stateless_rule import FirewallStatelessRule, FirewallStatelessRuleDict
from .port_range import PortRange, PortRangeDict
from .transit_gateway_route_table_route import TransitGatewayRouteTableRoute, TransitGatewayRouteTableRouteDict


class Explanation(SdkBaseModel):
    acl: Optional[AnalysisComponent] = Field(default=UNSET, alias="Acl")
    acl_rule: Optional[AnalysisAclRule] = Field(default=UNSET, alias="AclRule")
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The IPv4 address, in CIDR notation."""

    addresses: Optional[list[str]] = Field(default=UNSET, alias="Addresses")
    """The IPv4 addresses, in CIDR notation."""

    attached_to: Optional[AnalysisComponent] = Field(default=UNSET, alias="AttachedTo")
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zones."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The IDs of the Availability Zones."""

    cidrs: Optional[list[str]] = Field(default=UNSET, alias="Cidrs")
    """The CIDR ranges."""

    component: Optional[AnalysisComponent] = Field(default=UNSET, alias="Component")
    customer_gateway: Optional[AnalysisComponent] = Field(default=UNSET, alias="CustomerGateway")
    destination: Optional[AnalysisComponent] = Field(default=UNSET, alias="Destination")
    destination_vpc: Optional[AnalysisComponent] = Field(default=UNSET, alias="DestinationVpc")
    direction: Optional[str] = Field(default=UNSET, alias="Direction")
    """The direction. The following are the possible values: egress ingress"""

    explanation_code: Optional[str] = Field(default=UNSET, alias="ExplanationCode")
    """The explanation code."""

    ingress_route_table: Optional[AnalysisComponent] = Field(default=UNSET, alias="IngressRouteTable")
    internet_gateway: Optional[AnalysisComponent] = Field(default=UNSET, alias="InternetGateway")
    load_balancer_arn: Optional[str] = Field(default=UNSET, alias="LoadBalancerArn")
    """The Amazon Resource Name (ARN) of the load balancer."""

    classic_load_balancer_listener: Optional[AnalysisLoadBalancerListener] = Field(
        default=UNSET, alias="ClassicLoadBalancerListener"
    )
    load_balancer_listener_port: Optional[int] = Field(default=UNSET, alias="LoadBalancerListenerPort")
    """The listener port of the load balancer."""

    load_balancer_target: Optional[AnalysisLoadBalancerTarget] = Field(default=UNSET, alias="LoadBalancerTarget")
    load_balancer_target_group: Optional[AnalysisComponent] = Field(default=UNSET, alias="LoadBalancerTargetGroup")
    load_balancer_target_groups: Optional[list[AnalysisComponent]] = Field(
        default=UNSET, alias="LoadBalancerTargetGroups"
    )
    """The target groups."""

    load_balancer_target_port: Optional[int] = Field(default=UNSET, alias="LoadBalancerTargetPort")
    """The target port."""

    elastic_load_balancer_listener: Optional[AnalysisComponent] = Field(
        default=UNSET, alias="ElasticLoadBalancerListener"
    )
    missing_component: Optional[str] = Field(default=UNSET, alias="MissingComponent")
    """The missing component."""

    nat_gateway: Optional[AnalysisComponent] = Field(default=UNSET, alias="NatGateway")
    network_interface: Optional[AnalysisComponent] = Field(default=UNSET, alias="NetworkInterface")
    packet_field: Optional[str] = Field(default=UNSET, alias="PacketField")
    """The packet field."""

    vpc_peering_connection: Optional[AnalysisComponent] = Field(default=UNSET, alias="VpcPeeringConnection")
    port: Optional[int] = Field(default=UNSET, alias="Port")
    """The port."""

    port_ranges: Optional[list[PortRange]] = Field(default=UNSET, alias="PortRanges")
    """The port ranges."""

    prefix_list: Optional[AnalysisComponent] = Field(default=UNSET, alias="PrefixList")
    protocols: Optional[list[str]] = Field(default=UNSET, alias="Protocols")
    """The protocols."""

    route_table_route: Optional[AnalysisRouteTableRoute] = Field(default=UNSET, alias="RouteTableRoute")
    route_table: Optional[AnalysisComponent] = Field(default=UNSET, alias="RouteTable")
    security_group: Optional[AnalysisComponent] = Field(default=UNSET, alias="SecurityGroup")
    security_group_rule: Optional[AnalysisSecurityGroupRule] = Field(default=UNSET, alias="SecurityGroupRule")
    security_groups: Optional[list[AnalysisComponent]] = Field(default=UNSET, alias="SecurityGroups")
    """The security groups."""

    source_vpc: Optional[AnalysisComponent] = Field(default=UNSET, alias="SourceVpc")
    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state."""

    subnet: Optional[AnalysisComponent] = Field(default=UNSET, alias="Subnet")
    subnet_route_table: Optional[AnalysisComponent] = Field(default=UNSET, alias="SubnetRouteTable")
    vpc: Optional[AnalysisComponent] = Field(default=UNSET, alias="Vpc")
    vpc_endpoint: Optional[AnalysisComponent] = Field(default=UNSET, alias="VpcEndpoint")
    vpn_connection: Optional[AnalysisComponent] = Field(default=UNSET, alias="VpnConnection")
    vpn_gateway: Optional[AnalysisComponent] = Field(default=UNSET, alias="VpnGateway")
    transit_gateway: Optional[AnalysisComponent] = Field(default=UNSET, alias="TransitGateway")
    transit_gateway_route_table: Optional[AnalysisComponent] = Field(default=UNSET, alias="TransitGatewayRouteTable")
    transit_gateway_route_table_route: Optional[TransitGatewayRouteTableRoute] = Field(
        default=UNSET, alias="TransitGatewayRouteTableRoute"
    )
    transit_gateway_policy_table: Optional[AnalysisComponent] = Field(default=UNSET, alias="TransitGatewayPolicyTable")
    transit_gateway_policy_table_entry: Optional[AnalysisTransitGatewayPolicyTableEntry] = Field(
        default=UNSET, alias="TransitGatewayPolicyTableEntry"
    )
    transit_gateway_attachment: Optional[AnalysisComponent] = Field(default=UNSET, alias="TransitGatewayAttachment")
    component_account: Optional[str] = Field(default=UNSET, alias="ComponentAccount")
    """The Amazon Web Services account for the component."""

    component_region: Optional[str] = Field(default=UNSET, alias="ComponentRegion")
    """The Region for the component."""

    firewall_stateless_rule: Optional[FirewallStatelessRule] = Field(default=UNSET, alias="FirewallStatelessRule")
    firewall_stateful_rule: Optional[FirewallStatefulRule] = Field(default=UNSET, alias="FirewallStatefulRule")


class ExplanationDict(TypedDict):
    acl: NotRequired[AnalysisComponentDict]
    acl_rule: NotRequired[AnalysisAclRuleDict]
    address: NotRequired[str]
    addresses: NotRequired[list[str]]
    attached_to: NotRequired[AnalysisComponentDict]
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
    cidrs: NotRequired[list[str]]
    component: NotRequired[AnalysisComponentDict]
    customer_gateway: NotRequired[AnalysisComponentDict]
    destination: NotRequired[AnalysisComponentDict]
    destination_vpc: NotRequired[AnalysisComponentDict]
    direction: NotRequired[str]
    explanation_code: NotRequired[str]
    ingress_route_table: NotRequired[AnalysisComponentDict]
    internet_gateway: NotRequired[AnalysisComponentDict]
    load_balancer_arn: NotRequired[str]
    classic_load_balancer_listener: NotRequired[AnalysisLoadBalancerListenerDict]
    load_balancer_listener_port: NotRequired[int]
    load_balancer_target: NotRequired[AnalysisLoadBalancerTargetDict]
    load_balancer_target_group: NotRequired[AnalysisComponentDict]
    load_balancer_target_groups: NotRequired[list[AnalysisComponentDict]]
    load_balancer_target_port: NotRequired[int]
    elastic_load_balancer_listener: NotRequired[AnalysisComponentDict]
    missing_component: NotRequired[str]
    nat_gateway: NotRequired[AnalysisComponentDict]
    network_interface: NotRequired[AnalysisComponentDict]
    packet_field: NotRequired[str]
    vpc_peering_connection: NotRequired[AnalysisComponentDict]
    port: NotRequired[int]
    port_ranges: NotRequired[list[PortRangeDict]]
    prefix_list: NotRequired[AnalysisComponentDict]
    protocols: NotRequired[list[str]]
    route_table_route: NotRequired[AnalysisRouteTableRouteDict]
    route_table: NotRequired[AnalysisComponentDict]
    security_group: NotRequired[AnalysisComponentDict]
    security_group_rule: NotRequired[AnalysisSecurityGroupRuleDict]
    security_groups: NotRequired[list[AnalysisComponentDict]]
    source_vpc: NotRequired[AnalysisComponentDict]
    state: NotRequired[str]
    subnet: NotRequired[AnalysisComponentDict]
    subnet_route_table: NotRequired[AnalysisComponentDict]
    vpc: NotRequired[AnalysisComponentDict]
    vpc_endpoint: NotRequired[AnalysisComponentDict]
    vpn_connection: NotRequired[AnalysisComponentDict]
    vpn_gateway: NotRequired[AnalysisComponentDict]
    transit_gateway: NotRequired[AnalysisComponentDict]
    transit_gateway_route_table: NotRequired[AnalysisComponentDict]
    transit_gateway_route_table_route: NotRequired[TransitGatewayRouteTableRouteDict]
    transit_gateway_policy_table: NotRequired[AnalysisComponentDict]
    transit_gateway_policy_table_entry: NotRequired[AnalysisTransitGatewayPolicyTableEntryDict]
    transit_gateway_attachment: NotRequired[AnalysisComponentDict]
    component_account: NotRequired[str]
    component_region: NotRequired[str]
    firewall_stateless_rule: NotRequired[FirewallStatelessRuleDict]
    firewall_stateful_rule: NotRequired[FirewallStatefulRuleDict]
