# CAT1 negatives: "share" without deprecated SS method/path context
shareholders = company.get_shareholders
sharepoint_url = "https://myco.sharepoint.com"
is_shareable = resource.shareable?
share_count = inventory.count

# CAT2 negatives: "home" and "personal" NOT in API URL context
home_dir = Dir.home
homepage = "https://example.com/homepage"
personal_data_flag = record.personal_data_flag
personal_email = profile.personal_email
destination = "workspace"
# Safe replacement paths
safe1 = "#{base}/folders/#{folder_id}/children"
safe2 = "#{base}/folders/#{folder_id}/metadata"
safe3 = "#{base}/workspaces/#{workspace_id}/children"
safe4 = "#{base}/workspaces/#{workspace_id}/metadata"

# CAT3 negatives: "templates" as local file path, not SS API
local_template = "templates/email_template.html"
template_dir = File.join("templates", "output")

# CAT4 negatives: "page" NOT at a param-assignment boundary
page_title = "My Report"
has_next_page = cursor.has_next_page?
pdf_page = document.get_page(3)
pages_to_render = doc.page_count

# CAT6 negatives: file system copy (not SS SDK)
FileUtils.cp_r(src_folder, dst_folder)

# CAT7 negatives: viewer-related code without quotes around the word, no seat-type context
is_viewer_enabled = config.viewer_enabled?
viewer_panel = ViewerPanel.new
viewer_count = session.viewer_count

# CAT8 negatives: timestamp/count fields via hash literal (no dot accessor)
fields = {
  created_at: Time.now,
  updated_at: Time.now,
  total_count: 0
}
# page_size as non-SS config accessed via method, not key assignment
max_items = local_paginator.get_page_limit
