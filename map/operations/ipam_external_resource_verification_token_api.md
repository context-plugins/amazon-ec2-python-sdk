<!-- Generated file — do not edit; regenerated with the SDK. -->

# IpamExternalResourceVerificationTokenApi — operations

Accessor: `client.ipam_external_resource_verification_token_api` · Source: `amazon_ec2/apis/ipam_external_resource_verification_token_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ipam_external_resource_verification_token_api.create_ipam_external_resource_verification_token

- **Route**: `POST /?Action=CreateIpamExternalResourceVerificationToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_ipam_external_resource_verification_token(body: ActionCreateIpamExternalResourceVerificationTokenRequest | ActionCreateIpamExternalResourceVerificationTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateIpamExternalResourceVerificationTokenRequest` | `amazon_ec2/models/action_create_ipam_external_resource_verification_token_request.py` |
| `ActionCreateIpamExternalResourceVerificationTokenRequestDict` | `amazon_ec2/models/action_create_ipam_external_resource_verification_token_request.py` |

### client.ipam_external_resource_verification_token_api.delete_ipam_external_resource_verification_token

- **Route**: `POST /?Action=DeleteIpamExternalResourceVerificationToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ipam_external_resource_verification_token(body: ActionDeleteIpamExternalResourceVerificationTokenRequest | ActionDeleteIpamExternalResourceVerificationTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteIpamExternalResourceVerificationTokenRequest` | `amazon_ec2/models/action_delete_ipam_external_resource_verification_token_request.py` |
| `ActionDeleteIpamExternalResourceVerificationTokenRequestDict` | `amazon_ec2/models/action_delete_ipam_external_resource_verification_token_request.py` |

### client.ipam_external_resource_verification_token_api.describe_ipam_external_resource_verification_tokens

- **Route**: `POST /?Action=DescribeIpamExternalResourceVerificationTokens`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_ipam_external_resource_verification_tokens(body: ActionDescribeIpamExternalResourceVerificationTokensRequest | ActionDescribeIpamExternalResourceVerificationTokensRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeIpamExternalResourceVerificationTokensRequest` | `amazon_ec2/models/action_describe_ipam_external_resource_verification_tokens_request.py` |
| `ActionDescribeIpamExternalResourceVerificationTokensRequestDict` | `amazon_ec2/models/action_describe_ipam_external_resource_verification_tokens_request.py` |

