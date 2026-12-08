<!-- Generated file — do not edit; regenerated with the SDK. -->

# TagApi — operations

Accessor: `client.tag_api` · Source: `amazon_ec2/apis/tag_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tag_api.create_tags

- **Route**: `POST /?Action=CreateTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_tags(body: ActionCreateTagsRequest | ActionCreateTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateTagsRequest` | `amazon_ec2/models/action_create_tags_request.py` |
| `ActionCreateTagsRequestDict` | `amazon_ec2/models/action_create_tags_request.py` |

### client.tag_api.delete_tags

- **Route**: `POST /?Action=DeleteTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_tags(body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteTagsRequest` | `amazon_ec2/models/action_delete_tags_request.py` |
| `ActionDeleteTagsRequestDict` | `amazon_ec2/models/action_delete_tags_request.py` |

### client.tag_api.describe_tags

- **Route**: `POST /?Action=DescribeTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_tags(body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeTagsRequest` | `amazon_ec2/models/action_describe_tags_request.py` |
| `ActionDescribeTagsRequestDict` | `amazon_ec2/models/action_describe_tags_request.py` |

