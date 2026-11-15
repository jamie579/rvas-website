# rvas.co.uk — Rivelin Valley Allotment Society website

Static website for the Rivelin Valley Allotment Society (Roscoe Plantation
Allotments, Sheffield), built with [Hugo](https://gohugo.io) and hosted free
on GitHub Pages. Pushing to `main` publishes the site automatically via
GitHub Actions (`.github/workflows/hugo.yml`).

## Editing the site

All the words live in `content/` as Markdown files:

| File | Page |
|---|---|
| `content/_index.md` | Home page intro text |
| `content/about.md` | About us |
| `content/history.md` | Our history |
| `content/join.md` | Join us |
| `content/contact.md` | Contact and arranged visits |
| `content/volunteer.md` | Workplace volunteering, plot sharing and helping members |
| `content/tool-library.md` | Tool induction guidance and checklist links |
| `content/news/` | News posts (one file per post) |

### Adding a news post

Create a new file in `content/news/`, e.g. `plant-sale-2027.md`:

```markdown
+++
title = 'Plant sale 2027'
date = 2027-05-01
description = 'Our annual plant sale returns.'
+++

Body text here…
```

Commit and push (or edit directly on github.com and press *Commit changes*) —
the site rebuilds itself in about a minute.

### House rules for content

- **Never** put bank details, members' names, personal email addresses or
  phone numbers on the site. The only published contact is
  `rvascontact@gmail.com`.
- Only publish photos where people aren't identifiable, or where everyone
  pictured has agreed.
- Keep plot numbers, site maps, directions, access details and equipment or
  storage information off the public site, including downloads and metadata.
  Arrange visits and share practical details by email. The full constitution
  is available on request.
- British English, please.

### Tool induction forms

The main link is one combined online form for petrol and electric strimmers,
petrol and electric hedge cutters, and the Cobra CHIP650L petrol wood chipper.
The combined Google Form in the RVAS account was updated and published on
15 November 2026. Its nine safety groups and five tool outcomes match the
current PDF. The verified public responder URL and printable PDF link are in
`data/tool_induction.json`.
The combined form collects details, shared safety confirmations and a typed
sign-off once, with no date-entry fields. For each tool, members choose:

- **A:** ready to use, with no further help needed at present;
- **B:** a demonstration or refresher before use;
- **C:** supported practice or a technique check before solo use;
- **D:** no plans to use the tool at present.

Practice under observation is not a blanket requirement for experienced members.
These choices let the team identify who wants support; they are not automatic
permission for solo use.

The combined form collects a responder-entered email and saves responses to a
private sheet in the RVAS Drive folder **Tool Library – Inductions**. Native
new-response notifications are enabled for `rvascontact@gmail.com`.
Respondent email copies are **Off**; the webpage must not promise an automatic
emailed copy. Response summaries, editing and the one-response limit are disabled.

The longer individual forms and printable checklists remain in the collapsed
**Individual checklists** section. Their public responder URLs and manual links
are in `data/tool_checklists.json`. Never substitute edit links or response
spreadsheet links. Each individual form collects a responder-entered email, has response
copies set to **Always**, and saves to a private response sheet in the RVAS Drive
folder **Tool Library – Inductions**. Response summaries and response editing are
disabled. Members complete the forms in the first person and enter their own typed
sign-off. There are no demonstrator name or sign-off fields.
In all five individual forms, **Responses → More → Get email notifications for new responses** is
enabled while signed in as `rvascontact@gmail.com`, so the RVAS team can review
submissions from that inbox. A notification does not itself approve solo use.
The brush cutter and chainsaw forms have been withdrawn from public use.
Keep checklist changes consistent with the approved source guidance.

The combined printable form is `static/downloads/rvas-combined-tool-induction.pdf`
(three A4 pages, updated 15 November 2026 to include the chipper),
linked by `pdf` in `data/tool_induction.json`. Each tool also has a two-page A4
printable checklist in `static/downloads/`, linked by its `pdf` entry in
`data/tool_checklists.json`. Keep PDF wording consistent with the corresponding
online form. Paper copies have a member signature space; online submissions are
stored privately by RVAS. Keep the relevant manuals and
one PPE link within each tool category on the page.

The chipper's individual checklist is for the **Cobra CHIP650L, recoil start**.
Its 22 points use the Cobra CHIP650L / CHIP650LE manual and FISA 604 wood-chipper
guidance. Read the CHIP650L instructions, plus the engine manual supplied with the
actual machine. The checklist specifies a 16 m bystander distance (the manual's
50 ft rounded up), an 80 mm maximum wood diameter, safe feeding and full isolation
before clearing or opening the machine. The PPE note makes clear that a mesh visor
alone does not replace goggles. Generator scripts and source snapshots are in the
parent `RVAS_Tool_Forms` working folder.
The chipper online form was published and verified on 15 November 2026. All
43 items, including 22 numbered safety checks, match its definition. Its
responder-entered email, **Always** response copies, RVAS notifications and
private response sheet are configured as for the other individual forms.
The printable record asks members to return it to the Tool Librarian.

### Garden animation

The growing garden runs once on larger screens with a fine pointer. It is
disabled at widths up to 900px, on touch-first devices and when reduced motion
is requested. Resizing only the viewport height does not restart it.

## Local preview

```
brew install hugo   # once
hugo server         # then open http://localhost:1313
```

## Images

Put images in `static/images/` and reference them as `/images/filename.jpg`.
Resize photos to ≤1600px on the long edge before committing.
