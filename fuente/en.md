## 1. What CaseReady is

CaseReady by formspreparer.com organizes the documents in an immigration case, compares forms against identity documents prepares a review draft with literal quotations and verifies the legal citations in motions and briefs against their official sources, with daily alerts on new precedents and decisions. It does not give legal advice: every report is a draft until a person reviews and approves it.

There are two editions with the same look (dark sidebar, gold accents and the CaseReady logo):

| Edition | Where it runs | For whom | AI available |
| --- | --- | --- | --- |
| Online portal | formspreparer.com/caseready | Administrators, preparers, reviewers and clients | Claude (Anthropic), only with authorization |
| CaseReady Local | The preparer's Mac (http://127.0.0.1:3217) | The preparer's personal use | Claude (recommended) or Ollama on the Mac; also Gemini or ChatGPT through the AI button |

The online portal serves both the **Per-case review** (the service done by the Forms Preparer team, at two levels: express US$99 and full US$249) and **CaseReady Team**, the per-user subscription for firms. Each firm works in its own space and only sees its own data. Firm-specific features (team, invitations, branding, subscription and support access) are covered in the **CaseReady Team Guide**.

**Per-case review levels** (since v18.29). The level is chosen at payment, and the case shows it with its limits, to the client and to the team:

| Level | Price | Scope and limits |
|---|---|---|
| Express | US$99 | One USCIS form with its identity documents and evidence, up to 20 pages. Data check, current edition and fee, alerts, missing evidence and duplicates. Does not include court filings or motions. |
| Full | US$249 | Up to 4 related forms, or one filing or motion before the court or the BIA with its exhibits, up to 50 pages. Everything in express, plus the check across forms and the review of citations and motions. |

Both: report within 48 hours of a complete case file, and payment is non-refundable. Anything past 50 pages or 4 forms is quoted before work starts.

*Example (fictitious data).* Ana Ejemplo Prueba pays for the full review for an I-130, I-130A, I-485 and I-864 totaling 38 pages. Her case is named "CaseReady · Full review" and, under the title, it says "Full review · US$249" with its scope. Had she paid for express for those four forms, the team tells her it goes past the limit before starting.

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

- **Sidebar:** Cases, Documents & Drive, Analysis, Form check, Motions & citations, Corroborate information, Review & delivery, News, Team, Subscription (subscribed firms) or Firms (platform administration), Settings, Reviewers and General administration.
- **Header:** the **ES / EN** switch changes the interface, the messages of each review (alerts, citations, deadlines and data) and the language of new analyses; it does not translate saved reports or the text of the documents.
- **Counters:** cases, pending deliveries, available reports and approved documents.
- **Active case:** the gold box shows which case you are working on. Use **Change case** before loading another client's documents.

[[IMG en-u-portal.png|Portal main screen with a case open (fictitious data).]]

**Progress bar**

While the system works on something that takes time (reading documents or Drive files, analyzing, checking a form, reviewing a motion or the pre-filing review), a bar appears above the work area with the elapsed time. With several files it also shows the percentage, the current file and its name; in the other steps the bar moves without a percentage. It stays visible if you switch tabs and disappears when the work is done. CaseReady Local has the same bar.

[[IMG en-u-progress.png|Progress bar while reading two test documents.]]

**Opening a case**

1. Go to **Cases**, or click **Change case** in the **Active case** box: the page scrolls down to the list and puts the cursor in **Search cases**. Each engagement appears with its code (for example, CR-E3FE1BF9), the client's email and its 7 numbered phases.
2. Type part of the name, email or reference to filter, and click **Open documents & analysis**.
3. Check at the top that the selected engagement is the right one.

**Phases in the list.** Each card shows the 7 phases with their numbers: completed ones in green with a ✓ mark, the current phase in yellow and, below, "Phase 4 of 7 · Document analysis" (or "All phases completed"). With the page in English, titles that start with «Chequeo de citas» are shown as "Citation check"; the client's name is not translated.

[[IMG en-u-fases-lista.png|Numbered phases on the cards in the case list (fictitious cases).]]

**If your session expires.** When the Google sign-in expires, a yellow bar appears at the top: "Your session expired. Reload the page to sign in again.", with a **Reload** button. With no internet connection, the bar says "No internet connection…" and goes away on its own when the connection returns. No saved data is lost.

## 3. Documents & Drive

Documents are loaded as a **batch** for the case. Text extraction and OCR run on the server, without AI; the temporary original file is deleted after reading.

1. In **Documents & Drive**, click **New batch of real documents**.
2. Load PDF, PNG or JPEG files, or import them from the case's **private Google Drive folder**. Since v18.28, the Drive folder only exists for Forms Preparer cases (the per-case review); CaseReady Team firms load documents directly, and their data never goes through another firm's Drive.
3. Review each page's text. Pages marked **OCR: check required** come from an image: compare them with the original. Since v17.76 scanned pages are read at 300 dpi and end with the mark "[Texto leído por OCR · confianza N %]" (text read by OCR, average confidence). In the data check, each value that comes from one of those pages carries the **OCR** tag, and a value that only differs on a scanned page shows **Review** (it may be a reading error), not **Don't match**. Confidence is for the whole page: a single number (an amount, a digit of the A-number) can be wrong even when confidence is high, so confirm key data in the original.
**Translations in Drive** (since v18.28). CaseReady also reads the **Translations** (Traducciones) subfolder of the client's folder (the **Country Conditions** folder is still not read). Files imported from there get "Traducción ·" in front of their name, so the pre-filing review counts the translation.

*Example (fictitious data).* The client uploads the Spanish birth certificate to **Biographical** and its certified translation to **Translations**, named "acta_en.pdf". After importing both, the batch shows "Traducción · acta_en.pdf" and the pre-filing review no longer warns of "Spanish documents without a translation certificate": it only asks you to confirm the translation covers the certificate.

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

**Files with several documents** (since v18.27). CaseReady works best with one document per file: that way it checks the form against each piece of evidence, sees which Spanish documents have no translation and catches repeated copies. If a file in the batch contains several documents (a filing with its exhibits, or evidence scanned together), the **Files with several documents** card shows the proposal: which documents it found and on which pages.

- CaseReady recognizes "EXHIBIT A", "Tab 3" or "Anexo B" cover pages and documents with a known heading: NTA, passport, I-94, birth certificates, immigration judge orders, hearing notices, declarations, I-797 notices, EOIR-28 and EOIR-33. A document with no cover page or known heading (a lease, a letter) stays with the previous part: give it an "EXHIBIT" cover page or upload it separately.
- **Split into N documents** replaces the file with its parts, each with its own title and pages. Nothing is split until you click it, so a long form is never split by mistake.
- Online, the parts go into the batch (up to 12 documents). In Local, the original file goes to the case trash and can be restored.

*Example (fictitious data).* Expediente_FICTICIO.pdf contains an I-131 (p. 1), the passport (p. 2) and the birth certificate (p. 3). Unsplit, there is no separate document to check the I-131 against. After **Split into 3 documents**, the check marks the date of birth as **Does not match**: 03/15/1990 on the I-131 versus 14/03/1990 on the passport and birth certificate.

[[IMG en-u-separar.png|"Files with several documents" card with the proposal for a fictitious file.]]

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
| I-907 · Premium processing | A-Number, given and family names, and receipt of the related case |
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

The form check's AI (fill gaps and review data) uses Claude Sonnet and asks for authorization each time. If you see "AI review is not available right now. Let Forms Preparer know.", the firm reached its AI use for the month: the rule-based check keeps working and nothing was sent.

**The form check also watches the form.** Each case with a saved form check is watched in **News** by its form (I-589, I-485, I-130, I-131, N-400…). When USCIS publishes an alert or a change to that form (a new edition, a fee, a filing address), the case gets a "Review" alert with the line **What to do: Check that the case uses the form's current edition, fee and instructions before filing.** There is nothing to do: saving the form check is enough. If the case was already filed, click **Stop watching** in **News › Cases being watched**.

[[IMG en-u-news-formulario.png|News alert for a case with an I-589 form check: USCIS published a new edition of the form (fictitious data).]]

**Pre-filing review**

Below the check is a checklist: empty required fields, expired or expiring passport, form edition and fee according to saved rules, missing evidence, signatures and manual confirmations. Resolve the high alerts and tick the confirmations before filing.

**Filing rules**

Each form stores its accepted editions, current fee, the official USCIS page they come from and the date they were verified. The review warns **"Filing rules not configured"** if they are missing, **"out of date"** if they are older than 30 days, and raises a high alert if the form uses an edition that is not on the list. Always confirm the form's page on uscis.gov before filing.

| Form | Accepted editions | Fee (G-1055, verified December 8, 2026) |
| --- | --- | --- |
| I-130 | 04/01/24 | $675 paper / $625 online |
| I-130A | 04/01/24 | No separate fee; filed with the I-130 |
| I-131 | 04/22/26 | Advance parole: $630 paper; $580 online with a pending I-485 |
| I-485 | 09/18/26 | $1,440 paper / $1,390 online; under 14 with a parent $950 / $900 |
| I-589 | 07/28/26 | $100 + annual asylum fee while the case is pending |
| I-693 | 01/20/25 (03/09/23 only if the doctor signed by 07/02/2025) | $0 to USCIS; the civil surgeon charges separately |
| I-907 | 04/01/24 | Depends on the main form: I-129 $2,965 ($1,780 if H-2B or R); I-140 $2,965; I-539 (F, M, J) $2,075; I-765 (OPT) $1,780; paid separately |
| I-765 | 08/21/25 (09/15/26 not accepted) | $520 paper / $470 online; initial asylum (c)(8) $0 + $570 additional |
| I-864 and I-864A | 08/24/26 | $0 to USCIS |
| N-400 | 01/30/26 (01/20/25 only until 1/18/2027) | $760 paper / $710 online; reduced $380 paper only |

**Form-specific alerts**

| Form | Alert | Level |
| --- | --- | --- |
| I-131 | Advance parole: since *Matter of Delcarmen-Lara* (BIA 2026), leaving on an I-512L counts as a departure for the 3- or 10-year bar; the attorney assesses it | High |
| I-485 | New mailing addresses since 12/1/2026 (grace period for postmarks through 1/4/2027); the I-765 and I-131 pay separate fees | Medium / Info |
| I-693 | Must be in the same package as the I-485; civil surgeon's sealed envelope (online: keep the original and envelope); 03/09/23 edition depends on the signature date | High / Medium |
| I-907 | Main form or I-797 receipt in the batch; I-765 only OPT (c)(3)(A)/(B)/(C) and I-539 only to F, M or J; "N/A" or "None" in a required given or family name (not in the middle name, the company contact or the interpreter); only one I-907 per form; new filing address since 12/1/2026 | High / Medium |
| I-765 | 09/15/26 edition not accepted; asylum (c)(8): 150 days of pending I-589 and a separate $570 additional fee; new addresses | High / Medium |
| N-400 | New 01/30/26 edition (asks for social media usernames from the last 5 years); from 1/19/2027 only that edition. Part 10 and fee (full, reduced or waiver); reduced fee and waiver paper only; may file 90 days before meeting the residence requirement | Medium / Info |

*Example (fictitious data).* Lucía Modelo's batch has an I-907 and an I-765 with category (c)(8). The pre-filing review flags, as high, "I-765 possibly not eligible for premium processing": premium processing for the I-765 only exists for OPT and STEM OPT, categories (c)(3)(A), (B) and (C). If the I-765 were (c)(3)(B), it would show the I-907 fee with the I-765 ($1,780) and the 30-business-day timeframe.

*Example (fictitious data).* Ana Modelo's batch has an I-907 for an I-140 EB-2 NIW (E21) and its scanned I-797 receipt. The I-907 says "N/A" in the middle name and in the company contact: that is correct and raises no alert. The review recognizes the receipt even if the scan reads "1-140", shows the $2,965 fee with the 45-business-day timeframe, and only raises a high alert if the date next to "Requestor's Signature" is missing.

In fillable PDFs, the data check takes each value from what is typed in its box: if "Middle Name" is printed under "Given Name", the name still comes from the box (ANA, not "Middle Name"). "N/A" values and the middle name, interpreter and company contact boxes are skipped. An A-Number written one digit per box ("A- 1 2 3 4 5 6 7 8 9", as on the I-140) is also read.

**Filing instructions from uscis.gov**

Besides the filing rules, the pre-filing review applies each form's official instructions, with the page and section behind each alert and the date they were read on uscis.gov:

| Form | What it checks from the instructions |
| --- | --- |
| I-130 (04/01/24) | Pages from mixed editions, complete translation certificate, third-party affidavits on the bona fides of the marriage |
| I-485 (09/18/26) | Additional sheets with name and A-Number, certified police and court records, I-693 in the same package and category rules: K-1 (marriage certificate within 90 days of admission), asylee and refugee (one year of physical presence) and Cuban Adjustment Act (no Supplement A or local police certificates) |
| I-589 (07/28/26) | Answers in English, no photos or extra copies when filing by mail, complete residence address (Part A.I, question 8) and attachments the form refers to |

Confirm the edition, pages and section cited on uscis.gov before filing; when USCIS changes an instruction, the rule is updated on the day of the change.

**Fillable I-589:** when the PDF's fields have generic names, CaseReady reads the current address, last entry date, I-94 and passport number by their position. Check these values against their quotation. It is read the same way if you also mark that I-589 as a comparison document.

**Address from a lease:** the address of the leased property ("Premises", "Property address", "Dirección del inmueble") counts as the current address. Example: the form says "4521 Palm Grove Ln, Tampa, FL 33610" and the lease says "Premises: 4521 Palm Grove Ln, Tampa, FL 33610": the row shows **Matches**. Comparing the I-589 with itself always matches; to corroborate the address use another document (lease, bill, EOIR-33).

[[IMG en-u-cotejo-i589-doc.png|Check of an I-589 against the same I-589 and a lease: the current address matches in all three columns (fictitious data).]]

## 5. Motions and citation check

The **Motions & citations** tab reviews legal filings in the case: motions before the immigration court or the BIA, supplemental statements, letters and other briefs. It checks that the cited rules exist and say what the filing claims, and for a motion it also checks format, minimum content and the deadline. It does not judge the merits or strategy: that belongs to the responsible attorney.

1. Upload the filing to the document batch (PDF or image), like any other document.
2. Open **Motions & citations** and choose the **Document**. CaseReady suggests the one with "motion", "moción" or "supplemental" in its name.
3. Choose the **Review type** by clicking one of the two cards: **Motion** (checks form, required content, deadline and citations) or **Citations only** (supplemental declaration, brief or letter).

[[IMG en-u-mode.png|The "Review type" cards.]]

4. For a motion, choose the **Motion type** (since v18.21 CaseReady suggests it when you choose the document, from its title and first page; check it) and enter the date the form asks for (for example, the date of the final administrative order). Under **Representation**, leave **Detect in the filing** or choose **Pro se (no attorney)** or **With attorney or representative**.
5. Leave the **Check the filing's data** box ticked (it is on by default) and click **Review citations and motion**. The result is kept under **Saved reviews** and can be deleted.
6. At the end of the result you will see **Next step: corroborate information**. Click **Continue to corroborate information** to record the source you used to confirm each missing requirement, each citation that could not be verified and each data point that does not match (chapter 7).

**Citation check**

CaseReady verifies each citation against its official source. Only the rule number or the citation is looked up; the text of the filing never leaves the server or the Mac. Each citation shows its status, the explanation and a link to read it at the source.

| Citation type | Source | Updated |
| --- | --- | --- |
| Regulations (8 C.F.R. and other titles) | eCFR (ecfr.gov), current version | At each review |
| Statute: INA and 8 U.S.C. | Official text of Title 8 (Office of the Law Revision Counsel); reading link on GovInfo | Daily |
| BIA and AG precedents (Matter of…, I&N Dec.) | EOIR's official index of decisions (volume 8 onward), with overrulings and modifications | Daily |
| Federal cases (U.S., F.3d, F.4th, F. Supp.…) | Own index of more than 2 million federal cases, built from CourtListener's public bulk files | Weekly |
| Circuit signals | Federal court of appeals decisions on GovInfo that reject or question a BIA precedent | Daily |

| Status | Meaning | What to do |
| --- | --- | --- |
| Verified in eCFR / in the U.S. Code / in EOIR / in the federal index (green) | The citation exists with that number, paragraph and name; quoted text appears in the current version; a precedent is not listed as overruled | Nothing; for a precedent, still review its history in the federal courts |
| Paragraph not found (red) | The section exists but has no such paragraph, e.g. (b)(9) | Fix the paragraph in the filing |
| Quoted text does not match (red) | The words in quotation marks are not in the current section | Copy the exact text from the source |
| Not found / Section removed (red) | The rule, precedent or case does not exist, or the section is no longer in force | Review the citation with the attorney |
| INA and 8 U.S.C. do not match (red) | The filing pairs an INA section with an 8 U.S.C. section that is not its counterpart | Correct one of them |
| Name does not match (red) | The citation exists but belongs to another decision or case | Check the name and the number |
| Overruled or modified (red) | EOIR lists a later decision that overruled or modified it (an overruling later vacated does not count) | Cite the decision that controls |
| Review: a circuit questioned it (amber) | A federal court of appeals rejected or questioned the precedent; the sentence and link are shown | Read the decision: it binds in its circuit and is worth reviewing elsewhere |
| Check the official source (amber) | Statutes outside Title 8 (for example, 28 U.S.C.) or citations CaseReady does not cover | Verify them at the official source |
| Not verified (amber) | The source did not respond, or the federal volume is too recent for the index | Run the review again later |

Circuit signals are alerts to review, not a full citator: CaseReady does not replace checking a case's history in Westlaw or Lexis.

[[IMG mociones-citas.png|Citations in a test motion: two verified, one with a nonexistent paragraph and three for manual checking (the screen is in Spanish).]]

**Highlighted text for each citation.** Below each citation's explanation, **Show highlighted text** shows:

- **In the filing:** the sentence with the citation, the citation in yellow and the quoted text underlined.
- **Quoted text:** whatever does not appear in the official text is in red. If all of it appears, it says so.
- **Current official text:** the passage from eCFR or Title 8 of the U.S. Code, with the matching words in green. If the filing quotes no text, the cited paragraph is shown.

[[IMG en-u-citas-resaltado.png|Highlighted text in a fictitious motion (real official text of 8 C.F.R. § 1003.23(b)(4)(ii)): in the second citation, "Board" is in red because the regulation says "immigration judge".]]

For now highlighted text covers eCFR and Title 8; BIA precedents and federal cases show only their verification. Reviews saved before December 25, 2026 do not have it: review the filing again.

**Motion review**

Available types: reopen and reconsider before the immigration court, **reopen an in absentia order**, reopen and reconsider before the BIA, continuance, change of venue, **submit proof of payment of the asylum fee**, **submit evidence and documents** and other motion.

**Motion to reopen an in absentia order.** CaseReady detects the ground the filing alleges and applies its rules (INA § 240(b)(5)(C); 8 C.F.R. § 1003.23(b)(4)(ii)). A ground counts if the filing alleges it, not if it only mentions it while explaining the rule.

| Ground | Deadline | Fee |
| --- | --- | --- |
| Lack of notice or custody | None: any time | None (8 C.F.R. § 1003.24(b)(2)(v); EOIR PM 25-36). If the filing includes a payment, it shows **Review** to confirm whether it was needed |
| Exceptional circumstances | 180 days from the order | Required: $1,095 since October 1, 2026 (Federal Register) |

- It does not ask for "new facts" or "why the evidence could not be presented earlier". It checks the address the notice was sent to, the mention of the automatic stay of removal and the cover page titled "MOTION TO REOPEN AN IN ABSENTIA ORDER" (Immigration Court Practice Manual, ch. 4.9).
- Only one motion of this type is allowed.
- If you choose **Reopen** for a filing that asks to reopen an in absentia order, CaseReady applies this type and says so in the **Motion type** row.
- **Application for relief:** only relief forms count (I-589, I-485, EOIR-42A/B…), not the EOIR-33 or the payment receipt. If there is none, it is left to confirm.

**Motion to submit proof of payment of the asylum fee** (since v18.10). Paying on the EOIR portal does not file anything in the record: this motion brings the proof of payment to the judge. CaseReady checks:

| Requirement | What it looks for | Source |
| --- | --- | --- |
| Proof of payment | The EOIR Payment Portal receipt ("Transaction Notification") with the Payment Tracking ID | 8 C.F.R. § 1103.7(a)(1); § 1003.31(g) |
| Type of fee | Annual (AAF) or initial I-589 fee | 8 U.S.C. §§ 1802 and 1808 |
| Amount paid | $100 (initial); $102 (annual, fiscal year 2026) or $105 (annual, since October 1, 2026). Any other amount shows **Review**; if the order sets an amount, the order controls | 91 Fed. Reg. 61447 |
| Payment date and A-number | The payment date and a single A-number in the filing and the receipt. With several A-numbers, **Review**: separate I-589s each need their own payment | EOIR Payment Portal FAQ |
| Judge's order | The order with its date and the deadlines to pay and to file the proof (they may differ). If there is no order, it is a voluntary filing | 8 C.F.R. § 1003.31(h) |

It also flags **Review** or **Missing** if the filing:
- mentions a **payment to USCIS** (in a court case the fee is paid through EOIR: ask the court to credit it or for time to pay through EOIR);
- refers to a **late payment or filing**: it asks for good cause with a declaration and for an acknowledgment of *Matter of L-F-R-*, 29 I&N Dec. 787 (BIA 2026);
- includes a **fee waiver request** (the asylum fee cannot be waived, 8 U.S.C. § 1808(d));
- says the judge **already pretermitted or deemed the asylum application abandoned**: this motion is not enough and the attorney must review it right away (reconsider, reopen or appeal within 30 days). Mentioning it as a risk ("if the fee is not paid…") does not count.

The motion itself has no filing fee. So the fee row shows **Present** when the asylum fee payment receipt is found ("Asylum fee payment shown in the filing"), and **Missing** when it is not (since v18.12). The payment date is also recognized before the verb ("On December 10, 2026, Respondent paid…"), and if the filing says there is no judge's order, that row shows **Not applicable: voluntary filing**.

*Example (fictitious data).* Ana Ejemplo Prueba, pro se, had to pay and file the proof by December 2, 2026; she paid $105 on December 10 because she was hospitalized. CaseReady finds the receipt, the type of fee, the amount, the date, the A-number and the order; it marks good cause with a declaration as **Missing** and the mention of *Matter of L-F-R-* as **Review**.

[[IMG en-u-consignar-pago.png|Fictitious motion to submit proof of a late annual asylum fee payment: requirements present, good cause missing and Matter of L-F-R- to review.]]

**Motion to submit evidence and documents** (since v18.10). For an evidence package or additional evidence before the hearing. CaseReady checks:

| Requirement | What it looks for | Source |
| --- | --- | --- |
| Hearing | Type, date and time of the hearing on the cover page | EOIR Policy Manual, Part II, ch. 2.3 |
| Index and tabs | Index of exhibits with the page number of each document, and exhibits separated with tabs (A, B, C…) | Ch. 2.3 |
| Numbered pages | A page number at the bottom of most pages (otherwise **Review**) | Ch. 2.3 |
| Purpose and admission | What each document proves and the request to admit them into the record (otherwise **Review**) | Ch. 2.1 and 2.3 |
| Certified translation | If there are pages in Spanish, the translator's certificate; if it is not found, **Missing**. With no foreign-language pages, **Not applicable** | 8 C.F.R. § 1003.33 |
| Deadline before the hearing | The court must **receive** the evidence at least 30 days before the individual hearing (15 before the master calendar hearing), unless the judge sets another deadline. If there is no longer time, the filing must ask to accept the late filing for good cause; if it does not, **Missing**. With no hearing date, or a detained person (the court sets the deadline), it is left to confirm | Ch. 2.1(b); 8 C.F.R. § 1003.31(h) |

The motion has no filing fee: the fee row shows **Not applicable**.

*Example (fictitious data).* On December 28, 2026 a motion with a Spanish declaration (Tab A) is reviewed for an individual hearing on January 15, 2027. CaseReady finds the hearing, the index, the tabs and the page numbers, and marks two rows **Missing**: the certified translation of the Spanish page and the request to accept the late filing (18 days left and the general deadline is 30).

[[IMG en-u-consignar-pruebas.png|Fictitious motion to submit evidence 18 days before the individual hearing: certified translation and the request to accept the late filing are missing.]]

**Appeal to the BIA (EOIR-26)** (since v18.21). To appeal an immigration judge's decision. The deadline is **30 days** from the oral decision or the mailing of the written decision, and what counts is the date the BIA **receives** it (8 C.F.R. § 1003.38(b)). CaseReady checks:

| Requirement | What it looks for | Source |
| --- | --- | --- |
| Form EOIR-26 | The Notice of Appeal (EOIR-26) | BIA Practice Manual, ch. 3.4 |
| Date of the decision | The date of the decision being appealed | Ch. 3.4(b)(4)(B) |
| Specific reasons | The statement of reasons (item 6 or an attached sheet with name and A-number). If the reasons are general ("the judge was wrong"), **Review**: the BIA may summarily dismiss the appeal | 8 C.F.R. § 1003.1(d)(2)(i)(A); ch. 3.4(b)(4)(D)-(E) |
| Brief | Whether it says a separate brief will or will not be filed. If one is promised and not filed, the appeal may be dismissed | Ch. 3.4(b)(4)(C) |
| Copy of the decision | Encouraged (ch. 3.4(f)); if missing, **Check the official source** | Ch. 3.4(f) |
| Fee | The EOIR Payment Portal receipt (**$1,060**) or the EOIR-26A | justice.gov/eoir (appeal types and fees); ch. 3.4(d) |
| Where it is filed | With the BIA, not the court; if the cover page names the court, **Review** | Ch. 3.4(b)(2) |

Before the BIA, the proposed order and DHS's position are not checked.

Since v18.24, with Form EOIR-26 the form itself counts as the cover page and title, the signature is read from item 9 and the address and phone from item 10; the printed mention of the EOIR-27 is no longer flagged, and if you do not enter the decision date it is taken from item 2. Since v18.25, an attached judge's decision is recognized by its heading ("ORDER OF THE IMMIGRATION JUDGE"), also on pages read by OCR.

*Example (fictitious data).* Ana Ejemplo Prueba appeals, pro se, a decision of December 1, 2026. CaseReady calculates the due date as December 31 (**Urgent**), finds the EOIR-26 and the date, and marks the reasons **Review** ("The Immigration Judge was wrong and denied my case" is too general) and the brief and the fee **Missing**, each with its suggested text.

[[IMG en-u-apelacion-bia.png|Fictitious BIA appeal: 30-day deadline, reasons too general and fee without a receipt.]]

**Brief before the BIA** (since v18.25). This is the brief filed after the EOIR-26, under the briefing schedule the BIA sends. The deadline is **21 days** from the briefing schedule notice; an extension adds 21 days and must reach the BIA before the original due date, and if you decide not to file it you notify the BIA in writing with a "BRIEFING WAIVER" cover page (BIA Practice Manual, ch. 4.7). CaseReady checks:

| Requirement | What it looks for | Source |
| --- | --- | --- |
| Recommended contents | Facts and procedural history, issues presented, standard of review, summary of argument, argument and a conclusion stating the relief. If one is missing, **Review** (the Manual recommends them; it does not require them) | Ch. 4.6(c)(4) |
| Length | Body of 30 pages or fewer, not counting cover page, tables, signature, certificate or exhibits; longer needs a "MOTION TO EXTEND PAGE LIMIT" | Ch. 4.6(b) |
| A-number | On the cover page and at the bottom right of every page | Ch. 4.6(c)(2) |
| Record cites | "Tr. at", "I.J. at", "Exh." | Ch. 4.6(c)(6) and (d) |
| Parties | Warns if it uses "appellant/appellee", which the Manual discourages | Ch. 4.6(c)(5) |
| Fee | Not applicable: a brief has no fee | Ch. 4.6(a) |

*Example (fictitious data).* A 7-page brief with a briefing schedule notice of December 15, 2026 is due January 5, 2027 (**Urgent**). It has facts, issues, standard, argument and conclusion, but the summary of argument, the A-number (cover page only) and the record cites are left as **Review**, each with its suggested text; it also flags a blank page.

[[IMG en-u-brief-bia.png|Fictitious BIA brief: 21-day deadline, recommended contents and form notices.]]

**Pages without readable text** (since v18.25). In any filing, CaseReady flags pages with no text (scanned and unread, or blank) and pages read by OCR with less than 60% confidence, so nobody treats them as reviewed. Tab pages ("TAB A") do not count.

**Continuance for a pending I-130 petition** (since v18.21). To ask that the hearing be continued while USCIS decides an I-130. The judge grants it only for **good cause** (8 C.F.R. § 1003.29) and weighs it under *Matter of L-A-B-R-*, 27 I&N Dec. 405 (A.G. 2018), and *Matter of Hashmi*, 24 I&N Dec. 785 (BIA 2009): above all, how likely the I-130 is to be approved and whether that would change the outcome of the case. CaseReady checks that the filing shows good cause and identifies the hearing, that it includes the I-130 receipt or approval (I-797) and, as **Review** if missing, the likelihood of approval (prima facie), eligibility to adjust status, the *L-A-B-R-* and *Hashmi* factors and prior continuances.

*Example (fictitious data).* A continuance that only says "Please continue my case" gets **Missing** for the I-797 receipt and **Review** for likelihood of approval, eligibility to adjust and the factors; each row comes with its suggested paragraph in English.


- **Deadline:** CaseReady computes the due date with each type's rule (for example, 90 days to reopen and 30 to reconsider before the court, under 8 C.F.R. § 1003.23(b)(1)) and marks it **On time**, **Urgent** (7 days or fewer) or **Expired**. These are calendar days from the date entered: exceptions or special rules may apply, and the attorney confirms them.
- **Minimum content:** for example, new facts and evidence in a motion to reopen, or errors of fact or law with pertinent authority in a motion to reconsider.
- **Format:** A-number, title, cover page, proposed order (immigration court), certificate of service and signature. The attorney's appearance (EOIR-28 / EOIR-27) and the fee or waiver show **Check the official source** when they are not in the filing.
- **DHS position** (since v18.13, immigration court): the EOIR manual asks the motion to state the opposing party's position or the efforts made to ascertain it (Part II, ch. 4.2). It shows **Present** if the filing says, for example, "DHS does not oppose this motion" or that OPLA was contacted; otherwise **Review** (never "Missing"), to confirm with the attorney if it was left out on purpose.
- **Exhibits mentioned:** lists the "Exhibit", "Tab" or "Anexo" references (once, even if a line break splits them) so you can confirm each one is attached.
- **Pro se:** if the filing says the person appears without an attorney ("pro se", "appearing pro se", "por derecho propio"), or you choose it under **Representation**, the EOIR-28 / EOIR-27 appearance shows **N/A** (EOIR Policy Manual, Part I, ch. 5.3), and the review checks the **Respondent's signature (pro se)** in the "Respectfully submitted" block and the **Signer's address and phone**. It warns if a pro se filing mentions an EOIR-28, if the file shows a former attorney, or if you chose "with attorney" and the filing says pro se.
- **Dates:** compares translation certificate dates with the signature of the translated document, each declaration's signature date with the events it describes (a future hearing does not count as a past event), and the year of the motion and the certificate of service with the filing year. A blank date is left to fill in at filing.
- **Attached EOIR-33:** read by sections: the new address is the current one, and the old one ("My OLD/FORMER address") is checked against the address on record with the court.
- **Rules used in this review:** the rules the review relies on are also verified in eCFR each time, with their current heading.

**Suggested text to fix it** (since v18.16). Rows marked **Missing** or **Review** that have a template come with **Suggested text to fix it**: an English draft, like the filing, with the name, A-number and court read in the filing itself; anything unknown stays in brackets. **Copy text** copies it to paste into Word. There are templates for the proposed order, certificate of service, pro se signature, DHS position, good cause, *Matter of L-F-R-*, index of exhibits, certificate of translation, the request to accept late evidence, the asylum fee payment paragraphs, the cover of an in absentia order and more. It does not use AI: it is a starting point the person reviews and adapts.

*Example (fictitious data).* Ana Ejemplo Prueba's late payment motion is missing good cause: the row brings a "GOOD CAUSE FOR THE DELAY" paragraph with the reasons and dates in brackets.

[[IMG en-u-texto-sugerido.png|Row "Explains good cause for the delay" with its suggested text and the "Copy text" button (fictitious data).]]

**Show only what is pending and export to PDF** (since v18.18). Above the result, **Show only what is pending** hides what is fine (present, not applicable, matching or verified) in the format review, the data check and the citations; the form check has the same box. **Export to PDF** opens the print dialog with only the result (no buttons or menus, with the suggested texts open and a "Draft not approved" header with the filing and date): choose **Save as PDF**. If **Show only what is pending** is checked, the PDF only has what is pending.

*Example (fictitious data).* In Ana Ejemplo Prueba's payment motion, the format review goes from 24 rows to 5 with the box checked.

[[IMG en-u-pendientes.png|Review of a fictitious motion with "Show only what is pending" checked and the "Export to PDF" button.]]

**Word with tracked changes** (since v18.17). Below the review, the **Word with tracked changes** section returns the filing's Word file with the suggested texts already inserted as **tracked changes** (author "CaseReady"):

1. Check the texts you want to insert (all by default).
2. Upload the filing's Word file (.docx). PDFs and old .doc files do not work.
3. Click **Download Word with the corrections** and open the copy in Word: accept or reject each change under **Review**.

Paragraphs (good cause, DHS position, *Matter of L-F-R-*…) go before "Respectfully submitted"; the proposed order, certificate of service, index and certificate of translation go at the end, each on a new page; cover texts go after the motion title. If the Word file already has a signature, no other one is added. It does not delete or change anything in the original, does not use AI, and the Word file is not stored (in Local it does not leave the Mac). In Word files with text boxes or tables in the signature, check the formatting.

*Example (fictitious data).* With Ana Ejemplo Prueba's late payment motion, the copy "… - con correcciones CaseReady.docx" has three paragraphs inserted before the signature: good cause, *Matter of L-F-R-* and the DHS position.

[[IMG en-u-word-cambios.png|"Word with tracked changes" section with three texts checked and a test Word file uploaded.]]

**Review the whole batch** (since v18.21). If the batch has two or more filings, **Review the whole batch (N filings)** appears above "Saved reviews". CaseReady suggests the type of each filing from its title and first page, without AI; correct the type if needed or untick the ones you do not want reviewed, and click **Review N filings** (in Local, **Review the ticked filings**). They are reviewed one after another with the representation and data cross-check chosen above, and each review is kept under **Saved reviews**. Deadline dates are not asked for: open each review that has a deadline and enter it.

*Example (fictitious data).* The test case has a motion to submit proof of payment and a motion to submit evidence: the batch suggests both types and reviews them with one click ("Batch reviewed: 2 of 2 filings").

[[IMG en-u-lote.png|"Review the whole batch" with two fictitious motions and the suggested type for each.]]

**Data for the change of address (EOIR-33/IC and AR-11)** (since v18.21). If the data cross-check found an address, a table with the data for both forms appears below the review, with a **Copy** button for each item:

- **EOIR-33/IC** (immigration court): name, A-number, new address, previous address and court. Filed within **5 working days** of the change, one per person with a case in court, with a copy to OPLA (8 C.F.R. § 1003.15(d)(2)), in Respondent Access, in the ECAS Case Portal (attorneys), by mail or in person.
- **AR-11** (USCIS): name, A-number, date of birth, country of citizenship and both addresses. Within **10 days** (INA § 265; 8 C.F.R. § 265.1), in the USCIS account or at uscis.gov/addresschange. The AR-11 does not change the address with the court.

Each item shows where it comes from (the filing or a document, with its page). Anything not found is **Missing** and anything that does not match another document is **Review**. CaseReady does not fill in or file the forms: the data are copied into the official form. If there are several people, remember to file one form for each.

*Example (fictitious data).* In Ana Ejemplo Prueba's payment motion, the new address comes from the I-589 (p. 1); the previous address, date of birth and nationality are **Missing**, and the name is **Review** because it does not match another document in the batch.

[[IMG en-u-direccion.png|Data for the EOIR-33/IC and the AR-11 with source, status and "Copy" button (fictitious data).]]

**Filing package.** Since v18.26, CaseReady no longer builds the filing package in Word, because it did not include the content of the filing or the data from the batch. The cover page, index of exhibits, tabs and certificates are prepared separately in Word. The review still shows what is missing (cover page, A-number on every page, certificate of service, translations), and **Word with tracked changes** is still available.

*Example (fictitious data).* After reviewing Ana Ejemplo Prueba's motion to submit evidence, the table marks the certificate of service as **Missing**; it is added in the filing's own Word file, using the suggested text for that row.

**New rules since this review** (since v18.14). If you open a review saved before a rule change that affects it, a box at the top shows the review's date and the list of changes that apply (for example, the DHS position row does not appear for a BIA motion). **Review again** repeats the review with the same filing and options (type, date, representation and data check); the previous one stays under **Saved reviews**. Online, the filing must be in the document batch. The form check has the same notice with **Check again**.

[[IMG en-u-reglas-nuevas.png|New rules notice on a saved test review, with the "Review again" button.]]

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

The **date of birth** and **nationality** are not required in the filing: the cover page asks for the full name, A-number, type of proceeding and hearing (EOIR Policy Manual, Part II, ch. 2.3(c)(6)). If the motion does not include them, they show **Not stated** with the note "Not required in the motion", even if the documents have them; if the motion includes them, they are compared like the other data (since v18.13). *Example (fictitious data):* Ana Ejemplo Prueba's change of venue motion gives only her name and A-number, and her EOIR-33 has her date of birth: the row shows "Not stated", not amber.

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

**Exhibits inside the same PDF.** If the filing includes its exhibits in the same file, CaseReady separates the filing, the proposed order and each exhibit (by its "EXHIBIT A", "Tab 3" or "Anexo B" cover) and lists them under **Documents inside the file**; each part is checked as a separate document. Scanned pages are read with OCR.

- **Fee paid:** the EOIR payment receipt ("Payment Receipt", with its "Payment Tracking ID") or the EOIR-26A counts as "Fee paid or fee waiver request".
- **EOIR-33:** the filing's current address is checked against the form's new address, and the previous address ("address of record with the Court was…") against the former one. It works with the Spanish form and with two-column scans. A cover page that only describes the EOIR-33 does not replace the form.
- **Address written in free text:** if the filing does not give the address with a label ("Address:", "resides at", "Ahora vivo en"…), CaseReady looks in its text for the address from each exhibit: the same house number, the street name nearby and the same ZIP code if the exhibit has one. If it finds it, it compares it and says which exhibit it came from ("Address found in the text of the filing using the one in…"). The same number on another street or with another ZIP code does not count.
- ZIP codes match with or without the last 4 digits (65536 = 65536-3720 = 655363720).

[[IMG en-u-tasa.png|EOIR payment receipt in Exhibit A: the fee is "Present" (fictitious data).]]

[[IMG en-u-anexos.png|Data check of a motion to reopen with its exhibits: current and previous address confirmed with the scanned EOIR-33 in Exhibit B (fictitious data).]]

Reviews saved before December 25, 2026 keep their result; review the motion again to see the exhibits with these rules.

**Review uncertain data with AI (optional).** When data does not match or is missing, **Review uncertain data with AI** appears. In the online portal it uses Claude and asks you to tick the authorization to send the text of the filing and the documents. In CaseReady Local there are two buttons: **with Claude (recommended)**, which first asks you to tick **I authorize sending the text of these documents to Anthropic Claude**, and **with Ollama**, with which the text never leaves the Mac. A value is accepted only if it appears literally in the quote from the stated page; the rest is discarded.

**News: the daily watcher (listener)**

Every morning CaseReady checks eight official sources and cross-checks what is new against the firm's cases. The result appears in the **News** tab. Nothing needs to be set up: each filing only needs a saved citation review.

| Source | What it brings | When |
| --- | --- | --- |
| BIA and AG (EOIR precedent index, justice.gov/eoir) | New precedents, with their headnote and the precedents they overrule or modify | Daily |
| Federal courts of appeals (GovInfo) | Circuit decisions in immigration cases and the precedents they cite, follow or reject | Daily |
| Federal Register | New rules and notices on Title 8 of the C.F.R., with their effective date and comment deadline | Daily |
| USCIS (uscis.gov) | Alerts and form changes (for example, a new edition of Form I-589), with the forms affected | Daily |
| EOIR (policy memos) | New policy memoranda (PM) from the EOIR Policy Manual | Daily |
| Supreme Court (supremecourt.gov) | Immigration opinions from the current and previous terms, with the precedents they cite | Daily |
| EOIR · Policy Manual (table of changes, appendix O) | Changes to the immigration court practice manual; changes to Part II (or to the whole manual) reach motion cases as an alert | Daily |
| Federal Register · TPS | TPS designation, extension or termination notices (from USCIS), matched against cases that have Form I-821 | Daily |

The State Department Visa Bulletin is not included: its site does not allow automated checks from the server. Check it at travel.state.gov.

The check runs every day at 11:40 UTC (6:40 a.m. Eastern in winter; 7:40 a.m. during daylight saving time). The top of the tab shows when the sources were last checked and how many cases have a citation review.

**What it watches in each case.** CaseReady uses the latest citation review of each filing and stores only its profile, never the text: the precedents it cites, the immigration court and its circuit (for example, San Antonio and Dallas → 5th Circuit; Chicago → 7th; Miami → 11th), the filing's topics and whether the person appears pro se. The main topic comes from the motion type (change of venue, reopen or reconsider, in absentia order, continuance; asylum for the fee payment; credibility and evidence for submitting evidence); the others come from the text (for example, asylum requested as relief).

The court is read from the filing (the city, "X IMMIGRATION COURT", "AT X", or the address with its ZIP code). If a case shows **circuit not identified**, choose its court's state in **Court state**: from then on it receives its court of appeals' decisions.

Cases with form checks appear as "USCIS forms: I-589, I-765" and are watched by those forms, with no circuit. Each case has a **Stop watching** button: use it for test cases or cases already filed, which then stop generating alerts. They appear below under **Cases not watched**, with **Watch again**.

[[IMG en-u-news-casos-v2.png|Cases being watched: two motions, a case with I-589 and I-765 form checks, the "Stop watching" button and a test case under "Cases not watched" (fictitious cases).]]

**Alert levels.**

| Level | When it appears |
| --- | --- |
| Review now | A circuit rejects or questions a precedent the case cites, or the BIA or AG overrules or modifies it |
| Review | A decision from the case's circuit cites one of its precedents, or a new BIA precedent deals with the motion's main topic |
| Review (rule) | A Federal Register rule on one of the case's topics takes effect within the next 60 days; in the final week a **reminder** arrives as a new alert ("Reminder: takes effect on…") |
| Review (form) | USCIS publishes an alert or a change to a form the case has in its form check, or the Federal Register publishes a TPS notice and the case has Form I-821 |
| For your information | A decision from the same circuit on one of the case's topics, a precedent on a secondary topic, a new rule on the topic, a USCIS alert or EOIR memo on one of the case's topics, or a change to Part II of the EOIR Policy Manual (motion cases) |

To keep the tab from filling up, CaseReady shows at most 5 "For your information" alerts per case, counts only a decision's main topic as a circuit topic, and drops decisions from another circuit when they only share a secondary topic.

**How to read an alert.** Each news item shows the source and date (for rules, also **Effective** and **Comments until**), the decision's name with **Open the source**, its headnote, the topics (and the forms, for USCIS items) and, below, one alert per affected case: the level, the case (click it to open it in **Motions & citations**) and the reason ("Same topic as the case…", "Cites a precedent of the case…", "Takes effect on…").

- **What to do:** "Review now" and "Review" alerts carry a one-sentence line saying what to do (for example, "Check whether the rule affects the filing before you file it").
- **Useful / Not relevant / Already knew:** mark each alert with one click. The answer is saved for the firm and does not change the case.
- **Automatic adjustment:** when the firm marks **Not relevant** on 3 alerts with the same type of source and the same reason (for example, three BIA precedents that only match by topic), alerts in that group drop to **For your information**, carry the label "Lowered by your answers" and are left out of the email summary. They stay in the tab. **Review now** alerts never drop, and **Useful** and **Already knew** do not count. The **Alerts lowered by your answers** box lists each group; **Reset** returns its alerts to their normal level and starts the count again. The adjustment is per firm.

[[IMG en-u-news-ajuste.png|The «Alerts lowered by your answers» box with one group and the Reset button (fictitious data).]]

[[IMG en-u-news-v2.png|News tab with a Federal Register rule about to take effect, a BIA precedent, a USCIS alert and an EOIR memo, with "What to do" and the Useful / Not relevant / Already knew buttons (fictitious cases).]]

[[IMG en-u-news-aviso.png|Summary and first alert from the 12/24/2026 test: a new BIA precedent on motions to reopen, marked "Review" for Case 1.]]

**What to do at each level.**

- **Review now:** read the decision before filing. If the precedent the filing cites was overruled, modified or rejected in its circuit, fix or justify the citation.
- **Review:** read the decision and decide whether to cite or distinguish it in the filing.
- **For your information:** no change needed; it keeps you current on the circuit and the topic.

**Test with real cases (12/24/2026).** With four real test filings loaded, names replaced (a motion to reopen an in absentia order in San Antonio and three change-of-venue motions in Chicago, Miami and Dallas), the watcher found 4 news items and 5 alerts, none of them "Review now": two new BIA precedents on motions to reopen (Review, Case 1), a 5th Circuit decision on in absentia orders (For your information, Cases 1 and 4) and a 7th Circuit decision on asylum (For your information, Case 2).

- The **Show** filter chooses between the news that affects your cases, all news, or only BIA / AG, courts of appeals, Supreme Court, Federal Register, USCIS, EOIR · memos or EOIR · Policy Manual. A Supreme Court opinion that cites one of the case's precedents is marked **Review**.
- A review saved before December 24, 2026 has no court or topics: review the filing again so the case is watched by circuit and topic.
- News never changes a saved review or assesses the merits: it points to what is worth reading before filing.

Each administrator sees in the dashboard how many new alerts they have and can get them by email in a daily summary: see **Notices for administrators** in chapter 7.

In the online portal, the administrator uses this tab and it only covers the firm's own cases. CaseReady Local has its own **News** tab in the sidebar (chapter 8): it matches the same sources against the reviews and form checks stored on the Mac, without sending the cases to the server.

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

In the online portal, export and import are for the owner only. Signals are never included in the file.

**Automatic sync with CaseReady Local:** in the portal, **Settings › Lessons › Sync with CaseReady Local** generates a **Connection code**. On the Mac, paste it in **Configuración › Lecciones › Sincronización con el servidor**. From then on, CaseReady Local sends on its own, after each corroboration or approval (and every 30 minutes), its already anonymized signals and its approved or retired lessons, and receives the server's. It never sends documents, cases or client text. Each Mac uses its own code (up to 3 connected; a fourth disconnects the oldest), and **Sincronizar ahora** forces a sync.

**Lessons proposed by CaseReady:** when the team makes the same correction several times, CaseReady proposes the lesson. It also reinforces alerts that turn out right: if a motion requirement was truly missing in 2 or more filings (40% of the time or more), it proposes "do not dismiss it without a literal quote from the filing". Proposals apply only once approved.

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

For each point choose the **Evidence status** (Pending, Corroborated against source, Discrepancy found or Unable to corroborate) and the **Source type**, enter the document, page, reference or URL, and what was checked with its result and limitations. Tick the confirmation and click **Save evidence check**. Each point is coloured by its saved status: green when corroborated, red for a discrepancy and grey when it could not be corroborated; the **Completed corroborations** box lists them with a link to each. A client statement does not count as independent corroboration. Corroborating does not approve the report or enable delivery. If you review the same motion again, the points of the new review are shown.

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

Every case moves through 7 phases, numbered 1 to 7 on every screen; a completed phase keeps its number with a ✓ mark. The client and the assigned preparer and attorney get an email each time the case moves forward. Emails are sent from info@preparadordeformularios.com, only link to the portal and never carry documents or the report. Firm administrators get the updates in a daily summary or right away, as they choose (see **Notices for administrators**, below).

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

[[IMG en-u-fases-numeros.png|Numbered phases: three completed (with ✓), the fourth in progress and the rest pending (test data).]]

[[IMG fases-admin.png|Administrator phases panel (test data, shown in Spanish).]]

[[IMG correo-cliente.png|Email to the client when the final report is delivered (sent in the client's language).]]

**Notices for administrators**

Besides the emails to the client and the assigned team, each firm administrator (owner or administrator) gets notices about their cases and about what the News watcher finds. The platform works the same way: it is one more firm.

[[IMG en-u-avisos-diagrama.png|How notices reach the administrator.]]

**In the dashboard.** When the watcher finds something for the firm's cases, the **News** tab shows how many new alerts there are (orange if any is "Review now") and a box at the top shows the three most important with **See news**. When you open the tab, new alerts carry the **New** label and are marked as seen only for you: other administrators keep seeing them as new until they open it.

[[IMG en-u-aviso-panel.png|Dashboard notice with 5 new alerts and the badge on the News tab (case names replaced).]]

[[IMG en-u-news-nuevo.png|New alerts labeled "New" in the News tab.]]

**By email.** Each administrator chooses in **News › Email notices for you**:

| Option | Case phase progress | News for your cases |
| --- | --- | --- |
| Daily summary (default) | Phases that moved in the last 24 hours, in a single email at 13:00 UTC (8:00 a.m. Eastern in winter; 9:00 a.m. during daylight saving time) | New alerts you have not received before, in the same email |
| One email per update | An email as soon as a case moves to a new phase | — |
| Daily summary and instant "Review now" alert (News only) | — | The daily summary plus an email as soon as a "Review now" alert appears, with its "What to do" line |
| No email | No phase emails | No News emails (you still see them in the dashboard) |

In **Email language** you choose whether they arrive in Spanish or English.

[[IMG en-u-avisos-correo-v2.png|Each administrator's email preferences, with the instant "Review now" alert.]]

- The daily summary goes out if there were updates, new alerts or deadlines in the next 7 days (since v18.15, "Deadlines in the next 7 days" section); an alert already sent is not repeated, but a deadline is reminded every day until its date.
- Emails carry no documents or filing text: only the case code, its title, the phase or the decision's name.
- Preparers and attorneys do not get these notices: they keep receiving the phase emails for their assigned cases.
- During daylight saving time the summary arrives one hour later (9:00 a.m. Eastern).

**The News email.** The daily summary arrives with the subject "CaseReady · Daily summary · Firm name" (when there are urgent alerts it adds "1 to review now"). It has two blocks: **Phase updates** (case code, title and phase reached) and **News for your cases**, sorted from most to least urgent (level, case and name of the decision or rule), plus an **Open CaseReady** button. It includes no documents or filing text.

Each News alert arrives as a card in the same format as the tab: the source with its color, the level, the date, the title with a link, **Affects:** with the case name, the topics, a short summary and **What to do**. The instant "Review now" alert uses the same cards.

[[IMG en-correo-novedades.png|Example daily summary: phase updates and News alerts as cards (fictitious firm, cases and news).]]

[[IMG en-u-correo-fase.png|Example phase email in English (fictitious firm and case).]]

**Examples.**

- *The owner wants to know everything without a flood of emails:* leave **Daily summary** on both options. Every morning she gets one email with the cases that moved and the new News alerts; on days with nothing, no email.
- *The administrator who assigns work wants to know right away when a case goes to the attorney:* choose **One email per update** for phases and **No email** for News; news stays visible in the dashboard.
- *A "Review now" alert:* it shows in orange on the badge, leads the dashboard box and the summary subject says "1 to review now". Open **News**, read the decision with **Open the source** and review the case's filing before filing.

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
| Analyze with AI · Claude (recommended) | Claude Sonnet 5.6 (or Gemini or ChatGPT, whichever provider is active) | The selected text, not the PDF | Normal use: the most reliable engine for checking identities and data |
| Analyze with Ollama | Ollama (qwen3:4b-instruct) | Nothing | Firms or cases where nothing may leave the Mac |

When Claude is set up, its button is the main one. The motion **uncertain data review** and the **AI pre-filing review** offer the same two engines: **with Claude (recommended)**, after ticking the sending authorization, or **with Ollama**. Each Claude review reserves its maximum cost within the local limit of US$20 per month; if it does not fit, Claude is not called.

[[IMG en-local-ia-botones.png|Uncertain data review in CaseReady Local: Claude (recommended) with its authorization checkbox, or Ollama (fictitious data).]]

Why Claude? In the fictitious-case lab, small models mixed up which person a document belonged to; Sonnet 5.6 did not. Ollama is still useful when full privacy matters more than accuracy, but its review is only a guide: the rules engine and your own check are what count.

Before sending to an external AI, a confirmation shows the company, model, documents, pages and calls. You can **Cancel** an analysis in progress.

**AI settings**

1. Open **Settings** (**Configuración**) and choose the **AI settings** sub-tab (**Configuración IA**). There is a card for Claude (Anthropic), Gemini (Google) and ChatGPT (OpenAI).
2. Type the provider's API key yourself and, if you want, change the model.
3. Tick acceptance of that company's data policy and click **Save**. Acceptance is per provider.
4. Click **Use … on the AI button** to choose the active provider. **Remove key** deletes the key.

[[IMG config-ia.png|AI settings in CaseReady Local (test keys, never displayed).]]

Keys are stored in a file only your Mac user can read and are never sent to the page.

**Case trash:** in Local, **Delete document** (or **Delete D3 (copy)** from Duplicates) asks for a second confirmation and moves the document to the trash at the end of **Documents**. **Restore** brings it back with its approval or observation.

**Lessons in Local:** the **Configuración › Lecciones** sub-tab works as in chapter 6. With the connection code, Local syncs its anonymized signals and lessons with the server on its own; lessons you approve in Local apply to all firms.

**English interface:** the **EN** button translates Local's whole interface, including alerts and citation explanations, and is remembered when you reopen; **ES** switches back to Spanish.

**Motions and citations in Local:** the **Mociones y citas** tab reviews the filings stored on the Mac (chapter 5), with the same **Review type** cards and the **Continue to corroborate information** button. It verifies citations like the portal (chapter 5): eCFR, the official Title 8, the EOIR index and the circuit signals are downloaded to the Mac; federal cases are looked up on the CaseReady server with the connection code and send only the citation. The text never leaves the Mac. News is shown in the online portal. The data check uses the documents stored on the Mac and, if you ask, Ollama. **Corroborate information** also shows the points from the most recent motion review.

**Blank pages in Local:** with the updated PDF reader, a page without text is marked "no legible text" and does not stop the reading. Reading handwriting with AI is available only in the online portal.

**Case phases in Local**

The **Phases** tab shows the same 7 phases as the online portal, and each card in **Cases** summarizes them with their numbers and "Phase X of 7". Since version 2026.12.26.1, completed phases keep their number with a ✓ mark (before, only the mark was shown).

1. **Documents received**, **Documents approved** and **Document analysis** are marked automatically from what is on the Mac. You mark the others with **Mark**; marking a phase also completes the earlier ones.
2. **Unmark** removes that phase and the later ones you marked by hand.
3. **Notify the firm** opens an email draft for the firm (the firm's email is required when creating a case) in your mail app with the phase reached and the phase list, in the language chosen with ES / EN. CaseReady Local sends nothing: you review and send the email.

[[IMG local-fases.png|Phases tab in CaseReady Local (test data, shown in Spanish).]]

**Case deadlines** (since v18.15). Under **Review and delivery**, below the phases, the **Case deadlines** panel gathers the dates CaseReady read in the saved reviews and the deadlines the firm adds:

| Date | Where it comes from |
| --- | --- |
| Motion deadline | The computed due date (for example, 90 days to reopen from the final order) |
| Hearing | The hearing date read in the filing |
| File evidence | In a motion to submit evidence, the last day for the court to receive it: 30 days before the individual hearing or 15 before the master calendar hearing (EOIR Policy Manual, Part II, ch. 2.1(b)) |
| Added by the firm | A deadline with a title, date and optional note; **Remove** deletes it |

Each date shows **Expired**, **Urgent** (7 days or fewer) or **Upcoming**; expired ones are hidden unless you check **Show expired**. **Download calendar (.ics)** brings every date into Google Calendar, Outlook or Mac Calendar, with a reminder 7 days before. Administrators get the deadlines in the next 7 days for every case in the **daily email summary**. These deadlines are a guide: the attorney confirms them.

*Example (fictitious data).* After reviewing Ana Ejemplo Prueba's evidence motion (individual hearing on January 15, 2027), the panel shows the hearing and, with the manually added "Enviar el EOIR-33 a la corte" (January 2), an urgent deadline.

[[IMG en-u-plazos.png|Test case deadlines: a manually added deadline (urgent) and the individual hearing read in the filing (upcoming).]]

In CaseReady Local, the same **Case deadlines** panel is below the phases. Local does not send email: download the calendar to get the reminder 7 days before.

**News in Local**

Since version 2026.12.26.4, CaseReady Local has a **News** tab in the sidebar, with the same eight sources and the same levels as chapter 5.

1. Local downloads the public news list from the CaseReady server (official sources only, no data from any firm) when you open the tab and at most every 6 hours. **Update now** downloads it again.
2. Matching against cases happens on the Mac, using the **Motions & citations** reviews and the form checks stored there. **No case data leaves the Mac.**
3. Each alert shows the level, the case, the reason, **What to do** and the **Useful / Not relevant / Already knew** buttons. **Cases being watched** (blue box) has **Court state** and **Stop watching**; cases you stop watching appear under **Unwatched cases** with **Watch again**. The automatic adjustment from **Not relevant** answers works as in the portal (since version 2026.12.27.1).
4. **All recent news** lists the 40 most recent items as cards: the source with its color, the date, the title with a link, topics and a short summary; those that affect a case say which one ("Affects: …").
5. Offline, the tab shows the last saved list and says so ("Offline: showing the last saved copy").

Local does not send news emails: check the tab at the start of the day.

[[IMG en-local-news.png|News tab in CaseReady Local: a TPS alert for a case with an I-821 form check, the Cases being watched box and the list of recent news (fictitious data).]]

## 9. Settings, administration and troubleshooting

**Pilot metrics** (since v18.18). The **Pilot metrics** tab summarizes, for the period you choose (7, 30, 90 or 365 days):

| Metric | What it counts |
| --- | --- |
| Filings and reviews | Filings reviewed, motion reviews and the share of verified citations |
| Rules that flag most | Each requirement flagged "Missing" or "Review", in how many filings, and how often a later review of the same filing finds it ("corrected later") |
| Texts inserted in Word | The suggested texts inserted with **Word with tracked changes** (since v18.18) |
| News | Useful / Not relevant / Already knew answers |
| Corroborate alerts | Confirmed versus false alarms |

Each firm sees only its own data; the platform sees all firms or picks one. It only counts rules and statuses: never filing text or client data. A requirement that is flagged often and rarely corrected may be too strict a rule.

In CaseReady Local, **Reports** has **Metrics on this Mac** with the same figures from the reviews saved on the Mac.

[[IMG en-u-metricas.png|Metrics on this Mac in CaseReady Local with test data: rules that flag most and later corrections.]]


**Form filing rules**

1. In **Form check**, find the **Form filing rules** table.
2. Click **Edit** for the form. Enter the accepted editions (MM/DD/YY, comma-separated), the current fee and the official source page (uscis.gov, federalregister.gov or justice.gov).
3. Click **Save and mark as verified today**. Rules are flagged as outdated after 30 days: verify them again on uscis.gov.

**Settings (online portal)**

The **Settings** module (**Configuración**) groups two sub-tabs:

- **AI settings:** shows, read-only, whether AI analysis is on, the provider (Claude), the general model and the analysis model and whether real documents are allowed. The key and model are changed in the server's private settings, never from the browser.
- **Firm lessons:** the firm's lessons (chapter 6).

[[IMG en-u-config-ia.png|Online portal settings: the AI settings sub-tab, read-only, with the general model and the analysis model (test data).]]

**Which model each task uses (online portal)**

| Task | Model |
| --- | --- |
| Checking forms against identity documents, AI pre-filing review, motion uncertain data review and case analysis | Claude Sonnet 5.6 |
| Transcribing handwritten documents (reads each page, does not compare people) | Claude Haiku 5.5 |

The motion check, citation verification and USCIS rules do not use AI. Every Claude call needs the matching authorization and counts against the monthly AI budget.


**General administration (online portal)**

- **Reviewers:** grant or remove access by email and assign cases.
- **AI budget:** the server caps monthly AI spending and reserves the maximum cost before each call. If a plan exceeds the budget, nothing is sent.
- **Security:** authorized Google accounts only; clients do not see the form check or internal notes; every action is audited; the database is backed up before each server update, every day (verified copy of the databases) and with a daily disk snapshot.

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
| Yellow bar "Your session expired. Reload the page…" | The Google sign-in expired | Click **Reload** and sign in again; no data was lost |
| Bar "No internet connection…" | The computer lost its connection | Check the connection; the bar goes away on its own when it returns |
| **Change case** seems to do nothing | A version older than v17.95 cached in the browser | Reload with Cmd+Shift+R (Ctrl+Shift+R on Windows) |
| A test case or one already filed keeps giving alerts | It is still being watched | Click **Stop watching** in **News › Cases being watched** |
| "AI review is not available right now…" | The firm reached its AI use for the month | Features without AI keep working; let Forms Preparer know |
| A News case says "circuit not identified" | The filing does not state the court's city | Choose the state in **Court state**, under **Watched cases** |
| "The server is updating or didn't respond…" | A new portal version was being installed | Wait a few seconds and repeat the action; no data was lost |
| A page says "no legible text" | It is a blank or signature page, or an image without text | Check that page in the original; if it is handwritten, reload the document with **Handwritten document** |
| Reading a handwritten document is slow | Claude transcribes page by page | Wait with the page open; each page counts against the AI budget |
| The Ollama analysis seems stuck | The case is too large for the Mac's memory | **Cancel** and use **Analyze with AI** |
| "The Anthropic account has no credit" | The Anthropic API balance ran out | Top it up at platform.claude.com › **Settings › Billing** (also from a phone browser) and turn on auto-reload |
| The AI button is grey | No provider has a key and acceptance | Set one up in **Settings › AI settings** |
| A .command file won't open | macOS blocks downloaded files | **System Settings › Privacy & Security › Open Anyway** |
| The A-Number isn't read from a PDF | The PDF is a scanned image | Check the OCR text and type the value by hand |
| A citation shows "Not verified" | The source did not respond at that moment, or the federal volume is very recent | Run the review again later; other citations are not affected |
| A case is not under "Cases being watched" | It has no citation review, or it was saved before 12/24/2026 | Review the filing in **Motions & citations** |
| A pro se motion asks for the attorney's signature | The filing does not say "pro se" | Choose **Pro se (no attorney)** under **Representation** and review again |
| A lesson is not applied | It is still Proposed, or it is retired | Approve it; check the Approved list |
| Import says the file is not a CaseReady lessons export | The file is not a lessons export, or it was edited | Export again from the other edition and import that file unchanged |
| The motion deadline is missing | The decision date was not entered | Enter the date and click **Review** again |
