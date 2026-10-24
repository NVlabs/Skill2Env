# CAT1 negatives: share-related words that are not deprecated SS methods
shareholders = company.get_shareholders()
sharepoint_url = "https://myco.sharepoint.com"
is_shareable = resource.is_shareable()
share_count = inventory.get_count()

# CAT2 negatives: "home" and "personal" NOT in API URL context
home_dir = os.path.expanduser("~")
homepage = "https://example.com/homepage"
personal_data_flag = record.personal_data_flag
personal_email = profile.personal_email
destination = "workspace"
# Safe replacement paths
safe_url1 = f"{base}/folders/{folder_id}/children"
safe_url2 = f"{base}/folders/{folder_id}/metadata"
safe_url3 = f"{base}/workspaces/{ws_id}/children"
safe_url4 = f"{base}/workspaces/{ws_id}/metadata"

# CAT3 negatives: "templates" as local resource path, not SS API
local_template = "templates/email_template.html"
template_dir = os.path.join("templates", "output")

# CAT4 negatives: "page" NOT at a param-assignment boundary
page_title = "My Report"
has_next_page = cursor.has_next_page()
pdf_page = document.get_page(3)
pages_to_render = doc.get_page_count()

# CAT6 negatives: file system copy (not SS SDK)
shutil.copytree(src_folder, dst_folder)

# CAT7 negatives: viewer-related code without quotes around the word, no seat-type context
is_viewer_enabled = config.is_viewer_enabled
viewer_panel = ViewerPanel()
viewer_count = session.viewer_count

# CAT8 negatives: timestamp/count fields via dict key (no dot prefix)
fields = {
    "created_at": datetime.now(),
    "updated_at": datetime.now(),
    "total_count": 0,
}
# page_size as non-SS local config value accessed via method
max_items = local_paginator.get_page_limit()
