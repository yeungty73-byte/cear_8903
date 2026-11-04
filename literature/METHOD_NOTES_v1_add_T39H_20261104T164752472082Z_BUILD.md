# Verified compile repair
Private research history.
Published baseline log failed at document start because expansion was forced on in XeTeX. The non-pdfTeX branch also misused tracking=50 and requested pdfTeX-only spacing. The compatibility patch preserves the pdfTeX branch, disables non-pdfTeX expansion and spacing, and separates the smallcaps tracking set from letterspace=50.
Both baseline and candidate receive the same compatibility correction. Full canonical patch includes this correction plus the source-cited panel and reference. Full-document impact map flags dependent passages without changing their scientific statuses automatically.
Compile completion: False. Error: RuntimeError('Compile failed in C:\\Users\\TimothyLeung\\cear_8903_repo\\met\\T39H_20261104T164752472082Z\\baseline; canonical source unchanged'). Canonical sources and PDFs unchanged; visual QA pending. Whole integrated-model revision remains outstanding.
