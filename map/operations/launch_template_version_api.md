<!-- Generated file — do not edit; regenerated with the SDK. -->

# LaunchTemplateVersionApi — operations

Accessor: `client.launch_template_version_api` · Source: `amazon_ec2/apis/launch_template_version_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.launch_template_version_api.create_launch_template_version

- **Route**: `POST /?Action=CreateLaunchTemplateVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_launch_template_version(body: ActionCreateLaunchTemplateVersionRequest | ActionCreateLaunchTemplateVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateLaunchTemplateVersionRequest` | `amazon_ec2/models/action_create_launch_template_version_request.py` |
| `ActionCreateLaunchTemplateVersionRequestDict` | `amazon_ec2/models/action_create_launch_template_version_request.py` |

### client.launch_template_version_api.delete_launch_template_versions

- **Route**: `POST /?Action=DeleteLaunchTemplateVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_launch_template_versions(body: ActionDeleteLaunchTemplateVersionsRequest | ActionDeleteLaunchTemplateVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteLaunchTemplateVersionsRequest` | `amazon_ec2/models/action_delete_launch_template_versions_request.py` |
| `ActionDeleteLaunchTemplateVersionsRequestDict` | `amazon_ec2/models/action_delete_launch_template_versions_request.py` |

### client.launch_template_version_api.describe_launch_template_versions

- **Route**: `POST /?Action=DescribeLaunchTemplateVersions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_launch_template_versions(body: ActionDescribeLaunchTemplateVersionsRequest | ActionDescribeLaunchTemplateVersionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeLaunchTemplateVersionsRequest` | `amazon_ec2/models/action_describe_launch_template_versions_request.py` |
| `ActionDescribeLaunchTemplateVersionsRequestDict` | `amazon_ec2/models/action_describe_launch_template_versions_request.py` |

