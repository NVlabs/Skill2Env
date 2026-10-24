// CAT1 negatives: words containing "share" but not deprecated SS methods/paths
import com.sharepoint.SharePointClient;
List<Shareholder> shareholders = company.getShareholders();
boolean isShareable = resource.isShareable();
int shareCount = inventory.getCount();

// CAT2 negatives: "home" and "personal" NOT in API URL context
String homeDir = System.getProperty("user.home");
String homepage = "https://example.com/homepage";
boolean personalDataFlag = record.personalDataFlag;
String personalEmail = profile.getPersonalEmail();
String destination = "workspace";
// Safe replacement paths — contain "folders/" but continue to /children or /metadata
String safeUrl1 = baseUrl + "/folders/" + id + "/children";
String safeUrl2 = baseUrl + "/folders/" + id + "/metadata";
String safeUrl3 = baseUrl + "/workspaces/" + id + "/children";
String safeUrl4 = baseUrl + "/workspaces/" + id + "/metadata";

// CAT3 negatives: "folders" and "workspaces" only in safe replacement paths (above)
// "templates" as a local resource path, not SS API
String localTemplate = "templates/email_template.html";
Path localTemplates = Paths.get("templates/output");

// CAT4 negatives: "page" variables NOT at a param assignment boundary
String pageTitle = "My Report";
boolean hasNextPage = cursor.hasNextPage();
Document pdfPage = document.getPage(5);
int pagesToRender = doc.getPageCount();
if (currentPage > 0) { render(); }

// CAT5 negatives: permalink as safe response field on Sheet/Row objects is a triage concern, not tested here

// CAT6 negatives: file system copy (not SS SDK)
Files.copy(sourceFolder, targetFolder, StandardCopyOption.REPLACE_EXISTING);

// CAT7 negatives: viewer-related code without seat-type context and without quotes around the word
boolean isViewerEnabled = config.isViewerEnabled();
ViewerPanel panel = new ViewerPanel();
String docViewerMode = "document_viewer_mode";
int numViewers = audience.getViewerCount();

// CAT8 negatives: timestamp fields stored in a map by string key rather than accessed via dot notation
HashMap<String, Object> fields = new HashMap<>();
fields.put("createdAt", now);
fields.put("updatedAt", now);
fields.put("totalCount", 0);
fields.put("totalPages", 0);
fields.put("resultsPerPage", 25);
