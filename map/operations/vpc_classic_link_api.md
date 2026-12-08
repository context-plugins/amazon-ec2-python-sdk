<!-- Generated file — do not edit; regenerated with the SDK. -->

# VpcClassicLinkApi — operations

Accessor: `client.vpc_classic_link_api` · Source: `amazon_ec2/apis/vpc_classic_link_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vpc_classic_link_api.describe_vpc_classic_link

- **Route**: `POST /?Action=DescribeVpcClassicLink`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_vpc_classic_link(body: ActionDescribeVpcClassicLinkRequest | ActionDescribeVpcClassicLinkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeVpcClassicLinkRequest` | `amazon_ec2/models/action_describe_vpc_classic_link_request.py` |
| `ActionDescribeVpcClassicLinkRequestDict` | `amazon_ec2/models/action_describe_vpc_classic_link_request.py` |

### client.vpc_classic_link_api.disable_vpc_classic_link

- **Route**: `POST /?Action=DisableVpcClassicLink`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_vpc_classic_link(body: ActionDisableVpcClassicLinkRequest | ActionDisableVpcClassicLinkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableVpcClassicLinkRequest` | `amazon_ec2/models/action_disable_vpc_classic_link_request.py` |
| `ActionDisableVpcClassicLinkRequestDict` | `amazon_ec2/models/action_disable_vpc_classic_link_request.py` |

### client.vpc_classic_link_api.enable_vpc_classic_link

- **Route**: `POST /?Action=EnableVpcClassicLink`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_vpc_classic_link(body: ActionEnableVpcClassicLinkRequest | ActionEnableVpcClassicLinkRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableVpcClassicLinkRequest` | `amazon_ec2/models/action_enable_vpc_classic_link_request.py` |
| `ActionEnableVpcClassicLinkRequestDict` | `amazon_ec2/models/action_enable_vpc_classic_link_request.py` |

