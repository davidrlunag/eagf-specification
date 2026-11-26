# Security and disclosure review

Review date 24 November 2026 · candidate revision 0.1

## Source and destination

The reading notes were prepared against the committed local `main` snapshot `71035d7aa564a2fac99b5e6b5ca7229426897ac5`. The source GitHub `main` resolves to `bcdb2bb6608b5e9c98dfd700ceb7bbe6ea34d83d`, 31 commits behind the selected local snapshot. All 12 source files represented by the notes have identical Git blobs at both tips. Untracked local material was excluded. The publication uses rights and source-status information from the files and treats historical dependency labels as review items where they diverge from the current covers.

The destination is the public `davidrlunag/eagf-specification` repository. The remote advertised zero refs, and local `main` was created by cloning that empty repository. Destination history and its index were empty during preparation. The release inventory identifies working-tree files only.

## Checks

- The package consists of original English prose, public external references, and synthetic fixtures. The authoring scope excludes source-file imports, third-party images and code, and private Git objects.
- The manifest matched all 19 Markdown files. All 88 relative links resolved to files in the candidate. The 11 external link occurrences resolved to seven public pages. The GitHub Security page was reachable, with private reporting availability still to be confirmed.
- All 12 source rows matched the IDs, versions, and owner and status fields in the pinned Git blobs. The Datatracker confirmed the linked individual Internet-Draft and revision.
- A targeted pattern scan found no credential signatures, email addresses, IPv4 addresses, local paths, private repository URLs, or known pilot identifiers. The content review covered customer and contract references, internal approvals, and operating details. Pilot data, customer records, internal assessments and approvals, operating details, platform source, and confidential index entries remain outside the package.
- The destination had an empty object store, index, and local refs. The only candidate files were untracked Markdown. The five synthetic cases were checked against their four manual criteria.
- Use the [licensing proposal](licensing-proposal.md) to verify permissions and identify applicable notices. The Datatracker provides the Internet-Draft text and its notices.

## Human review before publication

The source owners should validate the seven reading notes, including the distinct boundaries for Authority, Evidence, Trust, and Judgment. The editorial reviewer should reconcile legacy theory labels in Trust source dependencies and check the older labels for MANIFESTO-001 and BASELINE-002 in EAGF-000. The disclosure reviewer should authorize release of the repository name, commit identifiers, paths, dependency identifiers, and model owner names. The rights holder should confirm rights and attribution for the notes and decide publication and contribution terms.

Confirm the private disclosure channel and its maintainer before inviting reports. Record the chosen license and approval for an exact file list. If the scope, source version, or branch contents change, rerun the relevant checks before publishing.
