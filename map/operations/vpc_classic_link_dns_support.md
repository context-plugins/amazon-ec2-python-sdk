<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcClassicLinkDnsSupport — operations

Accessor: `client.vpc_classic_link_dns_support` · Source: `amazon_ec2/apis/vpc_classic_link_dns_support.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_classic_link_dns_support.describe_vpc_classic_link_dns_support

- **Route**: `POST /?Action=DescribeVpcClassicLinkDnsSupport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_classic_link_dns_support(body: ActionDescribeVpcClassicLinkDnsSupportRequest | ActionDescribeVpcClassicLinkDnsSupportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcClassicLinkDnsSupportRequest` | `amazon_ec2/models/action_describe_vpc_classic_link_dns_support_request.py` |
| `ActionDescribeVpcClassicLinkDnsSupportRequestDict` | `amazon_ec2/models/action_describe_vpc_classic_link_dns_support_request.py` |

### client.vpc_classic_link_dns_support.disable_vpc_classic_link_dns_support

- **Route**: `POST /?Action=DisableVpcClassicLinkDnsSupport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_vpc_classic_link_dns_support(body: ActionDisableVpcClassicLinkDnsSupportRequest | ActionDisableVpcClassicLinkDnsSupportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableVpcClassicLinkDnsSupportRequest` | `amazon_ec2/models/action_disable_vpc_classic_link_dns_support_request.py` |
| `ActionDisableVpcClassicLinkDnsSupportRequestDict` | `amazon_ec2/models/action_disable_vpc_classic_link_dns_support_request.py` |

### client.vpc_classic_link_dns_support.enable_vpc_classic_link_dns_support

- **Route**: `POST /?Action=EnableVpcClassicLinkDnsSupport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_vpc_classic_link_dns_support(body: ActionEnableVpcClassicLinkDnsSupportRequest | ActionEnableVpcClassicLinkDnsSupportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableVpcClassicLinkDnsSupportRequest` | `amazon_ec2/models/action_enable_vpc_classic_link_dns_support_request.py` |
| `ActionEnableVpcClassicLinkDnsSupportRequestDict` | `amazon_ec2/models/action_enable_vpc_classic_link_dns_support_request.py` |

