# Verified compile repair
Private research history.
Published baseline log failed at document start because expansion was forced on in XeTeX. The non-pdfTeX branch also misused tracking=50 and requested pdfTeX-only spacing. The compatibility patch preserves the pdfTeX branch, disables non-pdfTeX expansion and spacing, and disables automatic tracking for legacy fonts; the spacing context is restricted to pdfTeX. This is a controlled compatibility rebuild, not a prior diagnosis of the arithmetic overflow.
Both baseline and candidate receive the same compatibility correction. Full canonical patch includes this correction plus the source-cited panel and reference. Full-document impact map flags dependent passages without changing their scientific statuses automatically.
Compile completion: True. Error: None. Canonical sources and PDFs unchanged; visual QA pending. Whole integrated-model revision remains outstanding.
