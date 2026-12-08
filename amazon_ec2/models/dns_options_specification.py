from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dns_record_ip_type import DnsRecordIpTypeOrStr


class DnsOptionsSpecification(SdkBaseModel):
    dns_record_ip_type: Optional[DnsRecordIpTypeOrStr] = Field(default=UNSET, alias="DnsRecordIpType")
    """The DNS records created for the endpoint."""

    private_dns_only_for_inbound_resolver_endpoint: Optional[bool] = Field(
        default=UNSET, alias="PrivateDnsOnlyForInboundResolverEndpoint"
    )
    """Indicates whether to enable private DNS only for inbound endpoints. This option is available only for services
    that support both gateway and interface endpoints. It routes traffic that originates from the VPC to the gateway
    endpoint and traffic that originates from on-premises to the interface endpoint."""

    private_dns_preference: Optional[str] = Field(default=UNSET, alias="PrivateDnsPreference")
    """The preference for which private domains have a private hosted zone created for and associated with the specified
    VPC. Only supported when private DNS is enabled and when the VPC endpoint type is ServiceNetwork or Resource.
    ALL_DOMAINS - VPC Lattice provisions private hosted zones for all custom domain names. VERIFIED_DOMAINS_ONLY - VPC
    Lattice provisions a private hosted zone only if custom domain name has been verified by the provider.
    VERIFIED_DOMAINS_AND_SPECIFIED_DOMAINS - VPC Lattice provisions private hosted zones for all verified custom domain
    names and other domain names that the reso"""

    private_dns_specified_domains: Optional[list[str]] = Field(default=UNSET, alias="PrivateDnsSpecifiedDomains")
    """Indicates which of the private domains to create private hosted zones for and associate with the specified VPC.
    Only supported when private DNS is enabled and the private DNS preference is verified-domains-and-specified-domains
    or specified-domains-only."""


class DnsOptionsSpecificationDict(TypedDict):
    dns_record_ip_type: NotRequired[DnsRecordIpTypeOrStr]
    private_dns_only_for_inbound_resolver_endpoint: NotRequired[bool]
    private_dns_preference: NotRequired[str]
    private_dns_specified_domains: NotRequired[list[str]]
