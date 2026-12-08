<!-- Generated file — do not edit; regenerated with the SDK. -->

# TransitGatewayMulticastDomainApi — operations

Accessor: `client.transit_gateway_multicast_domain_api` · Source: `amazon_ec2/apis/transit_gateway_multicast_domain_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transit_gateway_multicast_domain_api.associate_transit_gateway_multicast_domain

- **Route**: `POST /?Action=AssociateTransitGatewayMulticastDomain`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def associate_transit_gateway_multicast_domain(body: ActionAssociateTransitGatewayMulticastDomainRequest | ActionAssociateTransitGatewayMulticastDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAssociateTransitGatewayMulticastDomainRequest` | `amazon_ec2/models/action_associate_transit_gateway_multicast_domain_request.py` |
| `ActionAssociateTransitGatewayMulticastDomainRequestDict` | `amazon_ec2/models/action_associate_transit_gateway_multicast_domain_request.py` |

### client.transit_gateway_multicast_domain_api.create_transit_gateway_multicast_domain

- **Route**: `POST /?Action=CreateTransitGatewayMulticastDomain`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_transit_gateway_multicast_domain(body: ActionCreateTransitGatewayMulticastDomainRequest | ActionCreateTransitGatewayMulticastDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTransitGatewayMulticastDomainRequest` | `amazon_ec2/models/action_create_transit_gateway_multicast_domain_request.py` |
| `ActionCreateTransitGatewayMulticastDomainRequestDict` | `amazon_ec2/models/action_create_transit_gateway_multicast_domain_request.py` |

### client.transit_gateway_multicast_domain_api.delete_transit_gateway_multicast_domain

- **Route**: `POST /?Action=DeleteTransitGatewayMulticastDomain`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_transit_gateway_multicast_domain(body: ActionDeleteTransitGatewayMulticastDomainRequest | ActionDeleteTransitGatewayMulticastDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTransitGatewayMulticastDomainRequest` | `amazon_ec2/models/action_delete_transit_gateway_multicast_domain_request.py` |
| `ActionDeleteTransitGatewayMulticastDomainRequestDict` | `amazon_ec2/models/action_delete_transit_gateway_multicast_domain_request.py` |

### client.transit_gateway_multicast_domain_api.describe_transit_gateway_multicast_domains

- **Route**: `POST /?Action=DescribeTransitGatewayMulticastDomains`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_transit_gateway_multicast_domains(body: ActionDescribeTransitGatewayMulticastDomainsRequest | ActionDescribeTransitGatewayMulticastDomainsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTransitGatewayMulticastDomainsRequest` | `amazon_ec2/models/action_describe_transit_gateway_multicast_domains_request.py` |
| `ActionDescribeTransitGatewayMulticastDomainsRequestDict` | `amazon_ec2/models/action_describe_transit_gateway_multicast_domains_request.py` |

### client.transit_gateway_multicast_domain_api.disassociate_transit_gateway_multicast_domain

- **Route**: `POST /?Action=DisassociateTransitGatewayMulticastDomain`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disassociate_transit_gateway_multicast_domain(body: ActionDisassociateTransitGatewayMulticastDomainRequest | ActionDisassociateTransitGatewayMulticastDomainRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisassociateTransitGatewayMulticastDomainRequest` | `amazon_ec2/models/action_disassociate_transit_gateway_multicast_domain_request.py` |
| `ActionDisassociateTransitGatewayMulticastDomainRequestDict` | `amazon_ec2/models/action_disassociate_transit_gateway_multicast_domain_request.py` |

