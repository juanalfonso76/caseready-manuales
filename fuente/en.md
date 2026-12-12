## 1. What CaseReady is

CaseReady by formspreparer.com organizes the documents in an immigration case, compares forms against identity documents and prepares a review draft with literal quotations. It does not give legal advice: every report is a draft until a person reviews and approves it.

There are two editions with the same look (dark sidebar, gold accents and the CaseReady logo):

| Edition | Where it runs | For whom | AI available |
| --- | --- | --- | --- |
| Online portal | formspreparer.com/caseready | Administrators, preparers, reviewers and clients | Claude (Anthropic), only with authorization |
| CaseReady Local | The preparer's Mac (http://127.0.0.1:3217) | The preparer's personal use | Ollama on the Mac, or Claude, Gemini or ChatGPT through the AI button |

The online portal serves both the **Per-case review** (the US$99 service done by the Forms Preparer team) and **CaseReady Team**, the per-user subscription for firms. Each firm works in its own space and only sees its own data. Firm-specific features (team, invitations, branding, subscription and support access) are covered in the **CaseReady Team Guide**.

**Principles that apply throughout this guide**

- **Privacy:** document text leaves the computer or server only when you authorize an external AI for each analysis.
- **Literal quotations:** every value and every observation shows the page and the sentence it comes from.
- **Human review:** the AI suggests; you decide. No report reaches the client without your review.
- **No silent cuts:** if a batch exceeds the limits, CaseReady rejects it and tells you; it never trims text without warning.

## 2. Getting started in the online portal

Sign in at **formspreparer.com/caseready** with your authorized Google account. The portal recognizes your role and shows only what applies to you.

| Role | What they see and can do |
| --- | --- |
| Firm owner | Everything an administrator can do, plus the team, branding, subscription, support access and lesson approval |
| Administrator | Every case of their firm: documents, analysis, form check, motions, corroboration, review and delivery, reviewers and administration |
| Preparer / attorney | Sees only their cases in “My cases”; the preparer advances phases and both record their review |
| Client | Their own case: the status of their documents and the final report once delivered |

If you work with more than one firm, the firm box in the sidebar shows **Switch firm**: pick the firm and the portal shows only its cases.

**Main screen**

- **Sidebar:** Cases, Documents & Drive, Analysis, Form check, Motions & citations, Corroborate information, Review & delivery, Team, Subscription (subscribed firms) or Firms (platform administration), Settings, Reviewers and General administration.
- **Header:** the **ES / EN** switch changes the interface and the language of new analyses; it does not translate saved reports.
- **Counters:** cases, pending deliveries, available reports and approved documents.
- **Active case:** the gold box shows which case you are working on. Use **Change case** before loading another client's documents.

[[IMG en-u-portal.png|Portal main screen with a case open (fictitious data).]]

**Progress bar**

While the system works on something that takes time (reading documents or Drive files, analyzing, checking a form, reviewing a motion or the pre-filing review), a bar appears above the work area with the elapsed time. With several files it also shows the percentage, the current file and its name; in the other steps the bar moves without a percentage. It stays visible if you switch tabs and disappears when the work is done. CaseReady Local has the same bar.

[[IMG en-u-progress.png|Progress bar while reading two test documents.]]

**Opening a case**

1. Go to **Cases**. Each paid engagement appears with its code (for example, CR-E3FE1BF9) and the client's email.
2. Click **Open documents and analysis**.
3. Check at the top that the selected engagement is the right one.

## 3. Documents & Drive

Documents are loaded as a **batch** for the case. Text extraction and OCR run on the server, without AI; the temporary original file is deleted after reading.

1. In **Documents & Drive**, click **New batch of real documents**.
2. Load PDF, PNG or JPEG files, or import them from the case's **private Google Drive folder**.
3. Review each page's text. Pages marked **OCR: check required** come from an image: compare them with the original.
4. For each document choose **Approve**, **Mark with observation** (with a note) or leave it pending. The client sees this status in their portal.

| Limit per batch | Value |
| --- | --- |
| Files | 12 |
| Size per file | 16 MB |
| Pages per PDF | 50 |
| Pages per analysis | 100 |
| Text per analysis | 300 KB |
| Analyses per engagement | 3 |

**Long readings:** reading a large PDF or a handwritten document keeps running on the server even if it takes several minutes; meanwhile you will see "Processing privately…". Keep the page open until the document appears in the batch.

**Blank pages:** a page with no legible text (a separator, signature page or stamp) no longer stops the reading. It stays in the batch with the notice **"[Página N sin texto legible: revisa el original]"** (page N has no legible text: check the original) and the label **No legible text: check the original**. A document is rejected only if no page has text.

**Handwritten documents (read with AI)**

Standard OCR does not handle handwriting well. For a handwritten document:

1. Tick **Handwritten document (read with AI)**, next to the file upload or the Drive import.
2. Tick **The client authorized sending the images of this document to Anthropic Claude.** Nothing is sent without that authorization.
3. Upload or import the document. The image of each page is sent to Claude for transcription; it is not stored there or on the server.
4. Check the text against the original: uncertain words appear as **[¿word?]**, unreadable ones as **[ilegible]**, and **[firma]** (signature), **[sello]** (stamp) and **[página en blanco]** (blank page) are marked too. Pages read this way carry the label **Handwriting read with AI: verification required**.

Each page counts against the monthly AI budget. Use this option only for handwritten documents: a typed document reads fine with standard OCR, at no cost.

[[IMG en-u-hw.png|The "Handwritten document" option with the client's authorization.]]

**Fillable PDFs:** CaseReady also reads the values typed into form fields (for example, the A-Number on the I-589). They appear at the end of the page under "Data written in the form fields".

**Duplicates**

- When you load a file already in the batch, a warning says whether it is an **exact copy** or a **version X% similar**.
- The **Duplicates detected** card lists each pair. For an exact copy, **Remove D3 (copy)** keeps only the original; for a similar version you can remove either one.
- It also flags **repeated entries in forms**: the same value in numbered fields, such as "Child 1" and "Child 2".
- Removing a document only takes it out of the batch; the original file is not touched.

[[IMG duplicados.png|"Duplicates detected" card (test data).]]

## 4. Form check

The form check places the **form** (the filled-in form, for example the I-589) side by side with the identity documents (passport, I-94, I-220A, certificates). The first extraction uses local rules, without AI.

1. Open **Form check**. CaseReady suggests the form (the document with the most typed data, or with the form number in its name) and detects the form type.
2. Read the hint under the form. If it says the document **"has little typed data"**, you picked a document that is not the filled-in form: change it.
3. Confirm the documents selected for comparison (the rest of the batch comes selected) and click **Check**.
4. Review each row. Every value shows its page and source sentence.

[[IMG cotejo.png|An I-589 checked against a passport (test data).]]

**Supported forms**

| Form | What it compares |
| --- | --- |
| I-589 · Asylum | Name, date and country of birth, A-number, passport, I-94 and last entry |
| I-485 · Adjustment of status | Identity, A-number, passport and I-94 |
| I-130 · Petition for alien relative | Petitioner and beneficiary data |
| I-130A · Spouse beneficiary | Identity, address and the parents (Parent 1 and Parent 2) against the birth certificate, whether the mother or the father comes first |
| I-864 · Affidavit of support | Sponsor and sponsored immigrant data |
| I-864A · Household member contract | Household member and sponsored immigrant data |
| I-131 · Travel document | Identity, A-number, receipt, nationality and I-94 |
| I-693 · Medical exam | Identity, A-number and U.S. address |
| I-765 · Employment authorization | Identity, A-number, receipt and I-94 |
| N-400 · Naturalization | Identity, A-number and residence data |

| Stamp | Meaning | What to do |
| --- | --- | --- |
| Match (green) | Same value on the form and the document, accepting different date formats, partial names or countries written as nationalities | Nothing |
| Mismatch (red) | The values differ | Correct the form or record the discrepancy |
| Pending (amber) | The value is missing on one side | Fill it in by hand or with AI |

**Form check actions**

- **Edit a value** and **Save changes**: it is marked as manual.
- **Fill gaps with AI** (requires authorization): accepts only values that appear literally on the page.
- **Review data with AI:** gives an opinion per row (Match, Mismatch, Doubtful). It does not change values or stamps.
- **Add discrepancies to the draft:** moves the red rows into the review report.
- **Export CSV** (Local edition) to open in Excel.

**Pre-filing review**

Below the check is a checklist: empty required fields, expired or expiring passport, form edition and fee according to saved rules, missing evidence, signatures and manual confirmations. Resolve the high alerts and tick the confirmations before filing.

**Filing rules**

Each form stores its accepted editions, current fee, the official USCIS page they come from and the date they were verified. The review warns **"Filing rules not configured"** if they are missing, **"out of date"** if they are older than 30 days, and raises a high alert if the form uses an edition that is not on the list. Always confirm the form's page on uscis.gov before filing.

| Form | Accepted editions | Fee (G-1055, verified December 8, 2026) |
| --- | --- | --- |
| I-130 | 04/01/24 | $675 paper / $625 online |
| I-130A | 04/01/24 | No separate fee; filed with the I-130 |
| I-131 | 04/22/26 (01/20/25 only until 12/20/2026) | Advance parole: $630 paper; $580 online with a pending I-485 |
| I-485 | 09/18/26 | $1,440 paper / $1,390 online; under 14 with a parent $950 / $900 |
| I-589 | — | $100 + annual asylum fee while the case is pending |
| I-693 | 01/20/25 (03/09/23 only if the doctor signed by 07/02/2025) | $0 to USCIS; the civil surgeon charges separately |
| I-765 | 08/21/25 (09/15/26 not accepted) | $520 paper / $470 online; initial asylum (c)(8) $0 + $570 additional |
| I-864 and I-864A | 08/24/26 | $0 to USCIS |
| N-400 | 01/20/25 | $760 paper / $710 online; reduced $380 paper only |

**Form-specific alerts**

| Form | Alert | Level |
| --- | --- | --- |
| I-131 | Advance parole: since *Matter of Delcarmen-Lara* (BIA 2026), leaving on an I-512L counts as a departure for the 3- or 10-year bar; the attorney assesses it | High |
| I-485 | New mailing addresses since 12/1/2026 (grace period for postmarks through 1/4/2027); the I-765 and I-131 pay separate fees | Medium / Info |
| I-693 | Must be in the same package as the I-485; civil surgeon's sealed envelope (online: keep the original and envelope); 03/09/23 edition depends on the signature date | High / Medium |
| I-765 | 09/15/26 edition not accepted; asylum (c)(8): 150 days of pending I-589 and a separate $570 additional fee; new addresses | High / Medium |
| N-400 | Part 10 and fee (full, reduced or waiver); reduced fee and waiver paper only; may file 90 days before meeting the residence requirement | Medium / Info |

**Fillable I-589:** when the PDF's fields have generic names, CaseReady reads the current address, last entry date, I-94 and passport number by their position. Check these values against their quotation.

## 5. Motions and citation check

The **Motions & citations** tab reviews legal filings in the case: motions before the immigration court or the BIA, supplemental statements, letters and other briefs. It checks that the cited rules exist and say what the filing claims, and for a motion it also checks format, minimum content and the deadline. It does not judge the merits or strategy: that belongs to the responsible attorney.

1. Upload the filing to the document batch (PDF or image), like any other document.
2. Open **Motions & citations** and choose the **Document**. CaseReady suggests the one with "motion", "moción" or "supplemental" in its name.
3. Choose the **Review type** by clicking one of the two cards: **Motion** (checks form, required content, deadline and citations) or **Citations only** (supplemental declaration, brief or letter).

[[IMG en-u-mode.png|The "Review type" cards.]]

4. For a motion, choose the **Motion type** and enter the date the form asks for (for example, the date of the final administrative order).
5. Leave the **Check the filing's data** box ticked (it is on by default) and click **Review citations and motion**. The result is kept under **Saved reviews** and can be deleted.
6. At the end of the result you will see **Next step: corroborate information**. Click **Continue to corroborate information** to record the source you used to confirm each missing requirement, each citation that could not be verified and each data point that does not match (chapter 7).

**Citation check with eCFR**

For each cited regulation (8 C.F.R. and other C.F.R. titles), CaseReady queries eCFR (ecfr.gov) and shows the section's current heading and a **View in eCFR** link. Only the rule number is sent to eCFR; the text of the filing never leaves the server or the Mac.

| Status | Meaning | What to do |
| --- | --- | --- |
| Verified in eCFR (green) | The section exists and is in force; the paragraph and, if quoted, the text appear in the current version | Nothing |
| Paragraph not found (red) | The section exists but has no such paragraph, e.g. (b)(9) | Fix the paragraph in the filing |
| Quoted text does not match (red) | The words in quotation marks are not in the current section | Copy the exact text from eCFR |
| Not in eCFR / Section removed (red) | The rule does not exist or is no longer in force | Review the citation with the attorney |
| Check the official source (amber) | Statutes (INA, 8 U.S.C.) and case law (Matter of…, federal cases): eCFR does not cover them | Verify them in the official source and their later history |
| Not verified (amber) | eCFR did not respond | Run the review again later |

[[IMG mociones-citas.png|Citations in a test motion: two verified, one with a nonexistent paragraph and three for manual checking (the screen is in Spanish).]]

**Motion review**

Available types: reopen and reconsider before the immigration court, reopen and reconsider before the BIA, continuance, change of venue and other motion.

- **Deadline:** CaseReady computes the due date with each type's rule (for example, 90 days to reopen and 30 to reconsider before the court, under 8 C.F.R. § 1003.23(b)(1)) and marks it **On time**, **Urgent** (7 days or fewer) or **Expired**. These are calendar days from the date entered: exceptions or special rules may apply, and the attorney confirms them.
- **Minimum content:** for example, new facts and evidence in a motion to reopen, or errors of fact or law with pertinent authority in a motion to reconsider.
- **Format:** A-number, title, cover page, proposed order (immigration court), certificate of service and signature. The attorney's appearance (EOIR-28 / EOIR-27) and the fee or waiver show **Check the official source** when they are not in the filing.
- **Exhibits mentioned:** lists the "Exhibit", "Tab" or "Anexo" references so you can confirm each one is attached.
- **Rules used in this review:** the rules the review relies on are also verified in eCFR each time, with their current heading.

[[IMG en-u-legal-next.png|Citations in the filing and the next step: "Continue to corroborate information" (fictitious data).]]

[[IMG mociones-plazo.png|Deadline of a test motion to reopen: 90 days from the final order, computed and marked on time (the screen is in Spanish).]]

**Data check**

With the box ticked, CaseReady compares the data in the filing with the other documents in the batch and, in the online portal, with the attorney assigned in the case. Each data point shows the value, the page and the literal quote on each side.

| Group | Data checked |
| --- | --- |
| Identity | Full name, A-number, date of birth, nationality |
| Address | Current address |
| Proceedings | Court or venue, immigration judge, hearing date, date of the order or decision |
| Representative | Attorney or representative, EOIR ID, Bar number |

| Result | Meaning | What to do |
| --- | --- | --- |
| Matches (green) | The filing's value matches every source | Nothing |
| Does not match (red) | It differs from every source, or the filing uses two different A-numbers (the page of each is shown) | Correct the filing or confirm which value is right; use a single A-number on every page |
| Review (amber) | It matches one source and differs from another, or it is a different address | Confirm with the most recent document; a new address with the client and the EOIR-33 |
| Not in the filing (amber) | It is in the documents but not in the filing. The full name and A-number are always flagged when missing, even if no document in the batch has them | Add it if the filing needs it (always the name and A-number, in the caption) |
| No source in the batch (amber) | It is in the filing but in no document | Verify it against the original document |

Data found in neither the filing nor the documents is listed under the table. Dates are compared by day, even when one carries a time and the other does not.

**How CaseReady reads the filing.** The data is found in the filing itself, without AI, in these caption formats:

| Filing format | Example (fictitious data) |
| --- | --- |
| Two-column caption separated by ")" | In the Matter of: ) LUCIA EJEMPLO GARCIA, ) File No.: A 123 456 789 ) Respondent. |
| Caption that the PDF returns on a single line | IMMIGRATION COURT MIAMI, FLORIDA In the Matter of: ) ) LUCIA EJEMPLO GARCIA … |
| Last name first | Respondent: GARCIA, Lucia Ejemplo |
| Capitals with the A-number beside the name | IN THE MATTER OF: LUCIA EJEMPLO GARCIA      A# 123-456-789 |
| Caption in Spanish | En el asunto de: Lucía Ejemplo García · Número A: 123456789 |
| Name inside the text | Respondent Lucia Ejemplo Garcia (A123456789) respectfully requests… |

- **A-number:** accepts A 123 456 789, A-123-456-789, A# 123-456-789, A123456789, File No., Alien No., A-Number and Número A.
- **Judge:** accepts Immigration Judge, Judge, Hon., Honorable and Juez de Inmigración, and keeps only the name (without "Hon.").
- **Next hearing:** accepts Next Hearing, Hearing Date, Master/Individual Hearing, Próxima audiencia and Fecha de la audiencia, with or without a time.
- **Court:** keeps the full venue (for example, MIAMI, FLORIDA).
- **Names:** compared regardless of capitals, accents or last-name-first order, so "GARCIA, Lucia Ejemplo" matches "Lucía Ejemplo García".
- Courtesy phrases ("Respondent respectfully requests…") are not taken as a name.

Reviews saved before December 12, 2026 keep their result; run the motion review again to see the data check with these rules.

[[IMG en-u-datos.png|Data check of a test motion: A-number and address to review (fictitious data).]]

**Review uncertain data with AI (optional).** When data does not match or is missing, **Review uncertain data with AI** appears. In the online portal it uses Claude and asks you to tick the authorization to send the text of the filing and the documents. In CaseReady Local it uses Ollama and the text never leaves the Mac. A value is accepted only if it appears literally in the quote from the stated page; the rest is discarded.

In the online portal the administrator uses this tab. In CaseReady Local it is in the sidebar as **Mociones y citas** and works the same way with the documents stored on the Mac.

## 6. Firm lessons

CaseReady learns from the team's corrections without retraining any model. Each time someone corrects a form-check value, approves or flags a document, corroborates information or fixes a citation, CaseReady saves an anonymized **signal** (no names, dates, A-numbers, receipt numbers or addresses) for 12 months. From those signals you write **lessons**: short rules that CaseReady applies from then on, only once they are approved.

The lessons screen is in Spanish. Buttons are named here in English with the on-screen label in parentheses the first time: **Propose lesson** (Proponer lección), **Approve** (Aprobar), **Edit** (Editar), **Retire** (Retirar), **Delete** (Borrar), **Export lessons** (Exportar lecciones), **Import lessons** (Importar lecciones), **Create lesson** (Crear lección) under **Recent signals** (Señales recientes).

**Lesson types**

| Type | What it does | Where it applies |
| --- | --- | --- |
| Alternative field label | Teaches the form check another way a field appears in documents, for example "Arribo al país" for the date of entry. It is a fixed rule and does not use AI | Form check |
| Instruction for the AI | Adds a rule to the AI's instructions, for example which address to take from the I-589. At most the 10 most recent approved instructions per module are used | Form check (AI fill) and pre-filing review |

**Create a lesson**

1. Open **Settings** (**Configuración**) and choose the **Firm lessons** sub-tab (**Lecciones** in Spanish). No case needs to be selected.
2. Choose the **Module**, **Type**, **Form** (or "All") and, if needed, the **Field**. An alternative label needs the field and the label exactly as it appears in the document (3 characters or more).
3. Write the rule. Optionally add a **before** and **after** example; it is anonymized when saved.
4. Click **Propose lesson**. It is saved as **Proposed** and does not apply yet.

Shortcut: in **Recent signals**, the **Create lesson** button opens the form with that correction's form, field and example already filled in; you only write the rule.

**Approve, edit and retire**

- **Approve** activates the lesson immediately. In the online portal, platform lessons are approved only by their owner (info@preparadordeformularios.com), and each firm's lessons by that firm's owner; administrators can propose but not approve. Each firm also uses the platform's approved lessons, read-only. In CaseReady Local you approve.
- **Editing** an approved lesson returns it to **Proposed** with a new version (v2, v3…); it must be approved again.
- **Retire** stops applying it without deleting it. **Delete** is only available for proposed lessons.
- Each lesson shows how many times it has been used.

[[IMG lecciones.png|Test lessons: a proposed alternative label and an approved instruction, with the buttons to share with Local (the screen is in Spanish).]]

**Share with CaseReady Local**

Lessons are shared between the online portal and CaseReady Local with a file:

1. In the source edition, click **Export lessons**. A JSON file downloads with the approved and retired lessons (proposed lessons are not exported).
2. In the other edition, click **Import lessons** and choose that file. CaseReady reports how many lessons are new, updated or unchanged.
3. A lesson is only updated when a newer version arrives; a lesson retired at the source is also retired at the destination.

In the online portal, export and import are for the owner only. Signals are never exported: they stay on the server or the Mac where they were created.

**Not yet covered:** the general AI analysis (timeline and observations) does not use lessons. The tab is only in administration: clients and reviewers do not see it.

## 7. Analysis, corroboration, review and delivery

The analysis reads the whole batch and produces a draft: summary, document classification, chronology (oldest to newest) and observations, each with its quotation.

1. In **Analysis**, choose the output language with **ES / EN**.
2. Confirm you reviewed the extracted text and authorize the AI. Without that authorization nothing is sent.
3. Click **Analyze documents**. The analysis runs in the background on the server and the screen checks its status every few seconds, so it can take several minutes without being cut off. Keep the page open until the draft appears.
4. Review the draft. Observations without a literal quotation are dropped automatically.

**Corroborate information**

The **Corroborate information** tab records which source you used to confirm each point. It has two parts:

- **Report observations:** each observation in the saved draft.
- **Motion and citations review:** the points from the case's most recent motion review: each requirement marked **Missing** or **Check the official source**, and each citation that was not **Verified in eCFR**. If everything was found and verified, it says so and there is nothing left.

For each point choose the **Evidence status** (Pending, Corroborated against source, Discrepancy found or Unable to corroborate) and the **Source type**, enter the document, page, reference or URL, and what was checked with its result and limitations. Tick the confirmation and click **Save evidence check**. A client statement does not count as independent corroboration. Corroborating does not approve the report or enable delivery. If you review the same motion again, the points of the new review are shown.

[[IMG en-u-corro.png|Corroborating a missing requirement in a test motion (fictitious data).]]

**Review & delivery**

- Record the preparer's review and, to close the case, an attorney's review.
- Generate the client report view. AI models do not appear in the client's report.
- Deliver the report: the client sees it in their portal next to the status of their documents.

**Reviewers:** the administrator grants reviewers access by email and assigns them cases. Each reviewer sees only what is assigned.

**Client portal**

Clients sign in with their Google account at the same address and see only their own case: **My portal**, **My documents** and **My report**. They do not see other clients, the form check, internal notes or administration controls.

- **Phases:** the case's 7 phases, each with its date.
- **Status of their documents:** every document you approved or marked with an observation, with its note.
- **My report:** the PDF and Excel (.csv) download is enabled only once you deliver the report.

The **Case status** card changes as the case moves forward:

| Situation | Title the client sees | Message |
| --- | --- | --- |
| No document reviewed yet | Waiting for your documents | Upload documents to your private folder to begin preparation |
| Documents approved or with notes | Documents under review | How many documents were reviewed, approved and have notes; with notes, it asks them to check My documents |
| Analysis recorded | Review in progress | The team completes its review before delivery is enabled |
| Report delivered | Your report is available | They can open it and save it as a PDF from My report |

The portal counts only the documents you have already approved or marked with an observation: document text is not stored on the server.

[[IMG portal-cliente.png|Client portal with the 7 phases (test data, shown in Spanish; the client can switch to EN).]]

**Case phases and email notifications**

Every case moves through 7 phases. The client and the assigned preparer and attorney get an email each time the case moves forward. Emails are sent from info@preparadordeformularios.com, only link to the portal and never carry documents or the report.

| Phase | How it completes | Who gets the email |
| --- | --- | --- |
| Payment confirmed | Automatically when Stripe confirms payment; the administrator can mark it by hand | Client and team |
| Documents received | Automatically with the first decision on a document, or by hand | Client and team |
| Documents approved | By hand, by the administrator or the assigned preparer | Client and team |
| Document analysis | Automatically when the analysis is saved | Client and team |
| Preparer review | Automatically when the preparer review is recorded | Client and team |
| Attorney review | Automatically when the attorney review is recorded | Client and team |
| Final report delivered | Automatically when the report is delivered | Client, preparer and attorney, with a secure link to the portal |

1. Open the case and go to **Review & delivery**. The **Case phases** panel shows the phases, the assigned team and the email log.
2. For a manual phase, click **Advance to "…" and notify the client**. Earlier phases are marked complete.
3. **Resend access to the team** sends the preparer and attorney their access again; **Retry pending emails** resends failed ones.

Automatic phases cannot be marked by hand, so no one skips the preparer or attorney review. Cases that existed before v8 do not receive emails for past phases.

[[IMG fases-admin.png|Administrator phases panel (test data, shown in Spanish).]]

[[IMG correo-cliente.png|Email to the client when the final report is delivered (sent in the client's language).]]

**Preparer and attorney portal**

1. In **Reviewers**, register the preparer and attorney with their Google email and assign them to the case. Each one gets an access email.
2. They sign in at formspreparer.com/caseready with that account and see **My cases**: only their assigned cases, with phases.
3. **Open case** shows the phases, document status and review. The preparer can advance manual phases; the attorney sees them but cannot advance them.

[[IMG portal-preparador.png|Preparer portal (test data).]]

## 8. CaseReady Local (Mac)

CaseReady Local keeps cases and text on the Mac. It opens as the **CaseReady Local** app and runs in the browser at http://127.0.0.1:3217.

**Included rules:** Local comes with the verified filing rules preloaded (chapter 4). To change one, use **Edit** in the **Filing rules** table; your change is kept when the app updates.

**Automatic updates**

Since December 9, 2026, CaseReady Local updates itself when it opens:

1. When the app opens, it checks whether a new version has been published on the CaseReady server.
2. It only installs packages signed with the CaseReady key. Before installing it keeps a copy of the current version and, if anything fails, rolls back on its own.
3. If an analysis is running, it waits until the next launch.
4. When done, macOS shows a notification with the installed version. Cases, keys and the database are untouched.

To turn them on for a new Mac, run **Activar actualizaciones automaticas.command** once. The log is kept in **update.log**, in the app's data folder.

**PDF reader:** the PDF reader is compiled on each Mac, so it does not arrive through automatic updates. When there is a new reader, open **Actualizar lector PDF.command** on the main Mac: it compiles and installs the reader and leaves a **Lector PDF para MacBook Air** folder on the Desktop with an installer for the Intel Mac.

**Full reinstall:** if ever needed, the **caseready-local** folder (iCloud Drive › Documents › Codex › 2026-08-05 › ha › personal) still has **actualizar.command**. If macOS blocks a .command file, go to **System Settings › Privacy & Security** and click **Open Anyway**.

**The two analysis buttons**

| Button | Engine | What leaves the Mac | When to use it |
| --- | --- | --- | --- |
| Analyze on this Mac | Ollama (qwen3:4b) | Nothing | Small or very sensitive cases |
| Analyze with AI · provider | Claude, Gemini or ChatGPT, whichever is active | The selected text, not the PDF | Large cases, or when Ollama is too slow |

Before sending to an external AI, a confirmation shows the company, model, documents, pages and calls. You can **Cancel** an analysis in progress.

**AI settings**

1. Open **Settings** (**Configuración**) and choose the **AI settings** sub-tab (**Configuración IA**). There is a card for Claude (Anthropic), Gemini (Google) and ChatGPT (OpenAI).
2. Type the provider's API key yourself and, if you want, change the model.
3. Tick acceptance of that company's data policy and click **Save**. Acceptance is per provider.
4. Click **Use … on the AI button** to choose the active provider. **Remove key** deletes the key.

[[IMG config-ia.png|AI settings in CaseReady Local (test keys, never displayed).]]

Keys are stored in a file only your Mac user can read and are never sent to the page.

**Case trash:** in Local, **Delete document** (or **Delete D3 (copy)** from Duplicates) asks for a second confirmation and moves the document to the trash at the end of **Documents**. **Restore** brings it back with its approval or observation.

**Lessons in Local:** the **Configuración › Lecciones** sub-tab works as in chapter 6; Local signals and lessons stay on the Mac until you export them.

**Motions and citations in Local:** the **Mociones y citas** tab reviews the filings stored on the Mac (chapter 5), with the same **Review type** cards and the **Continue to corroborate information** button. It only queries ecfr.gov with each rule number; the text never leaves the Mac. The data check uses the documents stored on the Mac and, if you ask, Ollama. **Corroborate information** also shows the points from the most recent motion review.

**Blank pages in Local:** with the updated PDF reader, a page without text is marked "no legible text" and does not stop the reading. Reading handwriting with AI is available only in the online portal.

**Case phases in Local**

The **Phases** tab shows the same 7 phases as the online portal, and each card in **Cases** summarizes them.

1. **Documents received**, **Documents approved** and **Document analysis** are marked automatically from what is on the Mac. You mark the others with **Mark**; marking a phase also completes the earlier ones.
2. **Unmark** removes that phase and the later ones you marked by hand.
3. **Notify the client** opens an email draft in your mail app with the phase reached and the phase list, in the language chosen with ES / EN. CaseReady Local sends nothing: you review and send the email.

[[IMG local-fases.png|Phases tab in CaseReady Local (test data, shown in Spanish).]]

## 9. Settings, administration and troubleshooting

**Form filing rules**

1. In **Form check**, find the **Form filing rules** table.
2. Click **Edit** for the form. Enter the accepted editions (MM/DD/YY, comma-separated), the current fee and the official source page (uscis.gov, federalregister.gov or justice.gov).
3. Click **Save and mark as verified today**. Rules are flagged as outdated after 30 days: verify them again on uscis.gov.

**Settings (online portal)**

The **Settings** module (**Configuración**) groups two sub-tabs:

- **AI settings:** shows, read-only, whether AI analysis is on, the provider (Claude), the model, whether real documents are allowed and the monthly budget. The key and model are changed in the server's private settings, never from the browser.
- **Firm lessons:** the firm's lessons (chapter 6).

[[IMG config-portal.png|Online portal settings: the AI settings sub-tab, read-only (test data; captured in Spanish).]]

**General administration (online portal)**

- **Reviewers:** grant or remove access by email and assign cases.
- **AI budget:** the server caps monthly AI spending and reserves the maximum cost before each call. If a plan exceeds the budget, nothing is sent.
- **Security:** authorized Google accounts only; clients do not see the form check or internal notes; every action is audited; the database is backed up before each server update.

**Email delivery (CaseReady Mailer)**

Notifications are sent by the **CaseReady Mailer** Apps Script of info@preparadordeformularios.com. The server signs every send with a shared key and the script rejects any request without a valid signature.

- The key is stored on the server and in the script's `MAIL_SECRET` property. Do not share it.
- If you change the script, redeploy it as a **Web app** (Execute as: me · Access: anyone). If the URL changes, it must be connected again on the server.
- A failed email shows as **Error** in the email log; use **Retry pending emails**.

**Troubleshooting**

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| The Form column is almost empty | A document that is not the filled-in form was chosen as the form | Create a new check with the form as the form document; delete the old one with **Delete this check** |
| "Text exceeds the limit" | The batch is over 300 KB or 100 pages, or a PDF over 50 pages | Remove documents or split the analysis |
| "Your session expired. Reload the page…" | The Google sign-in expired | Reload the page and sign in again; no data was lost |
| "The server is updating or didn't respond…" | A new portal version was being installed | Wait a few seconds and repeat the action; no data was lost |
| A page says "no legible text" | It is a blank or signature page, or an image without text | Check that page in the original; if it is handwritten, reload the document with **Handwritten document** |
| Reading a handwritten document is slow | Claude transcribes page by page | Wait with the page open; each page counts against the AI budget |
| The Ollama analysis seems stuck | The case is too large for the Mac's memory | **Cancel** and use **Analyze with AI** |
| The AI button is grey | No provider has a key and acceptance | Set one up in **Settings › AI settings** |
| A .command file won't open | macOS blocks downloaded files | **System Settings › Privacy & Security › Open Anyway** |
| The A-Number isn't read from a PDF | The PDF is a scanned image | Check the OCR text and type the value by hand |
| A citation shows "Not verified" | eCFR did not respond at that moment | Run the review again later; other citations are not affected |
| A lesson is not applied | It is still Proposed, or it is retired | Approve it; check the Approved list |
| Import says the file is not a CaseReady lessons export | The file is not a lessons export, or it was edited | Export again from the other edition and import that file unchanged |
| The motion deadline is missing | The decision date was not entered | Enter the date and click **Review** again |
