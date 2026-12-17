# Partner pre-arrival form: redesign hand-off

**Live page:** `https://partner.aelixar.com/08YNVEKGR3` (Laravel + Bootstrap 5, partner "Aether Connect Digital")
**Two different forms live here:**
- **The partner pre-arrival form** (the live partner.aelixar.com form, redesigned): `v2/` (Apple style), `v3/`, `v4/` (blue, latest). The root `index.html` shows v4. Sections 1–6 below.
- **The Aether Connect + BMO request form** (the client's V5 content), v5: `v5/blue/` and `v5/apple/`. Section 0 below.
- **The client links (17 Dec 2026):** `sites/aether-lead-magnet/` (for aether-lead-magnet.vercel.app): `/` = the partner form (5 steps) with the Aether Connect | BMO logos in the top bar, `/v2/` = the V5 request (3 steps); each has an Apple-style version at `apple/`. In v5 the blue step tracker is now one 3-segment pill bar with every step named at every width.
Every prototype runs locally and sends nothing. **Before/after images:** `preview/` (v2).

---

## 0. v5 (17 Dec 2026): the client's V5 content, in two designs

The client sent `Aether_Connect_BMO_Onboarding_V5.html`, a 3-step Aether Connect + BMO request form. On the user's instruction, v5 uses its content word for word in both of our designs:
- **Option 1, blue:** `v5/blue/`, the glass-card-on-colour system (v4 look). The hero sits beside the form on wide screens and above it on phones.
- **Option 2, Apple style:** `v5/apple/`, the white Apple-style system (v2 look). The hero is a large headline above the form; the guidance note sits in the sidebar on desktop.

Both are built by `tools/v5build/build.py` from the same pieces (`steps.html` + `app.js` + each design's CSS; edit those, then run the script), so their questions, rules and messages are identical.

**The flow:**
1. **About you:** banking product (BMO Chequing Account, Student GIC, Chequing + GIC), name, email, mobile with country code, country, planned status, and the two eligibility questions.
2. **Your arrival:** arrival date (within 12 months), province, city, then the questions that depend on the answers so far:
   - school and admission letter for international students
   - employer for workers
   - initial funds for any chequing choice
   - and passport and BMO history for everyone
3. **Review:** three summary groups with Edit, the Aether Connect privacy consent and the BMO acknowledgement, then "Finish preview".

V5's rules and messages are kept: the under-14 / not-for-yourself stop, "Student GIC is for international students", the 12-month arrival window and the two required consents. "Save draft on this device" is opt-in, stored in `localStorage` for 7 days (key `aelixar-prearrival-v5-draft`), with "Delete saved draft".

**v5 no longer matches the live partner form.** There are no PAN or passport numbers and no document uploads; V5 says verification happens later. Field names reuse the live names where the question is the same:

| Question | `name` | Values | Compared with the live form |
|---|---|---|---|
| Banking product | `bmo_service_radio` | `chequing_account`, `student_gic`, `chequing_and_gic` | **new value** `chequing_and_gic` |
| First / last name | `first_name`, `last_name` | text | same |
| Email address | `email` | text | same |
| Mobile number with country code | `phone_number` | one field, e.g. "+91 98765 43210" | same name; the code is typed, not picked |
| Country of residence | `current_country` | V5's 14 options | **new list** (live: India, Nepal) |
| Planned status in Canada | `immigration_status` | `Student`, `Work Permit`, `Permanent Resident`, `Other` | asked of everyone now; **new value** `Other` |
| At least 14 / applying for yourself | `is_14_or_older`, `applying_for_self` | Yes / No | same |
| Expected arrival date | `expected_arrival` | date, today to +12 months | same name |
| Province or territory | `province_territory` | 13 names | same |
| City | `city_in_canada` | text | same |
| School (students) | `canadian_institution` | text | same |
| Admission letter (students) | `has_admission_letter` | Yes / No / In progress | **new value** `In progress` |
| Employer (workers) | `employer_in_canada` | text | **new field** |
| Valid passport | `has_valid_passport` | Yes / No | same |
| Banked with BMO before | `existing_bmo_relationship` | No / Yes | same |
| Initial funds (chequing) | `initial_funds` | Yes / No / Guidance | **new field** (replaces `can_remit_500`) |
| Privacy consent | `consent` | Confirmed | same name, **new wording** |
| BMO acknowledgement | `bmo_acknowledgement` | Confirmed | **new field** |

Not in v5: `pan_number`, every file upload, `already_in_canada`, `landed_arrival_date`, `has_visa_document`, `can_remit_500`, `branch_name`, `partner_referral_code`, the plan and journey choice and the telecom journeys.

**Where v5 differs from the V5 file (for the client to confirm):**
- The top bar shows the Aether Connect and BMO logos, as V5 does: the official SVGs from the Aether Connect brand assets, margins trimmed. They are white on the blue option and in colour on the Apple option, and the favicon is the Aether Connect symbol. (The user OK'd using them on 17 Dec 2026.)
- Required questions are not starred; optional ones say "(optional)", where V5 uses red asterisks.
- The step names in the tracker ("About you", "Your arrival", "Review") are ours; V5 shows only "STEP 01 OF 03". The count reads "Step 1 of 3", and the tag "Canada newcomer services" is in normal case.
- V5's three floating tags ("Plans for your arrival", "Banking guidance", "Made for newcomers") are hidden in V5 itself, so they are left out.
- Yes/No questions are switches (blue) or tiles (Apple) instead of drop-downs. The answers are the same.
- The Help panel (Anjan Banerji, upload rules) is gone. Support is V5's care@aetherconnect.ai link in the top bar and footer.

---

## 1. v2–v4: what changed for the applicant (live partner form content)

| Before | After |
|---|---|
| One long scroll (about 3,400 px on a phone). The sidebar showed 4 steps at "25%" and never moved. | 5 short steps (6 for Telecom + Banking), each with its own Continue. The progress rail (desktop) and progress bar (phone) follow the real position. Finished steps can be reopened. |
| The user had to tick "Canada" and pick "Banking only" even though each was the only option. | Single options are pre-set and shown as context tiles. The only real choice on step 1 is Student GIC or Chequing. |
| Yes/No questions were dropdowns, two taps each (5 on the GIC form, 7 on Chequing). | One-tap Yes/No buttons. Statuses and SIM options are cards. |
| Consent was a dropdown with one option. | A checkbox. |
| Errors came as `alert()` pop-ups, or only from the server after submitting. | Errors appear under each field on Continue, the first one gets focus, and a status line counts them down as they're fixed. |
| Chequing asked for "expected arrival" and "arrival date if already landed" at once. | "Are you already in Canada?" first, then only the date that applies. |
| SIM: "Physical SIM (Home Delivery)", then again "SIM dispatch to: Home address". | One SIM question. `sim_dispatch_mode` is derived from it. |
| Native "Choose File / No file chosen" with limits in a paragraph. | Drop zones, file name and size, thumbnail, replace and remove, a live total against 5.2 MB, and per-file errors (over 2 MB, wrong type) as soon as a file is picked. |
| No review before submit. | A review step with every answer grouped and an Edit link per group. |
| The phone header overlapped its own "Menu" button; the step list was hidden on phones. | A sticky step header on phones, with a tappable "All steps" list and the action bar fixed to the bottom. |
| Off-brand: #0066cc, Segoe UI, a red border on the selected journey (reads as an error). | Aelixar logo colours only (navy #1362A6 for actions), the real logo mark, and a quiet Apple-style look (below). |

**Visual system: v4 = v3 "glass card on colour" (15 Dec 2026) + the client's first feedback (17 Dec 2026).** The latest version.
- **Background:** a slow, living glow in the logo blues (navy, blue, light blue) with a fine grain. v4 dropped cyan and aqua from the glow and the gradients because the client found v3 greenish.
- **The form** sits in a white card. A tracker of rounded tabs above it shows the steps: done steps get a white disc with a blue tick, and the current one is a white pill. On phones and tablets the current pill hugs its content from the left and the other step numbers share the rest of the bar (client feedback: the v3 pill was too wide with its content centred).
- **Fields:** 58 px tall and lightly filled, with the label inside. It sits in the middle while the field is empty and floats up once there is a value. A gradient tick appears when a typed answer is complete and valid.
- **Yes/No answers and statuses** use a sliding switch. The chosen side gets a white thumb that springs across.
- **Choice and plan cards:** the chosen one gets a navy-to-light-blue gradient border and a gradient tick.
- **Selection chips** at the top of each step show destination, journey, plan and service. On phones they sit in one swipeable row.
- **Documents:** a row each, with a format line and an Upload button. The icon turns into a tick once a file is added.
- **Buttons:** a navy gradient for the main action, with an arrow that nudges on hover.
- **Submit:** an animated tick and a short burst of confetti in the logo colours.
- **Motion:** everything rests under `prefers-reduced-motion`.
- **Type:** Plus Jakarta Sans (Google Fonts).
- **Footer:** centred at every width (client feedback).

**Earlier versions:**
- **v1:** "AI-ish" cards and icon tiles.
- **v2:** Apple-style white, in `v2/`. On 17 Dec 2026 the phone top bar got the "via Aether Connect Digital" line under the title, as v3 has (client feedback); it was hidden on phones before.
- **v3:** the first "glass card on colour", frozen in `v3/` (with the cyan/aqua glow).

The field names and logic are the same in every version.

Answers are kept in `sessionStorage` for the open tab only, so a refresh doesn't lose them. PAN, passport number, SIM number and files are never stored. The draft is cleared on submit, and "Start over" is in Help. Agencies fill this form for many applicants on one computer, so nothing is kept in `localStorage`.

---

## 2. Data contract: what is the same, what is produced differently

**Unchanged:** every field name in all three forms (`.js-banking-application-form`, the profile `step-form`, the finalize `step-form`), their actions, the `_token`, `submission_key`, `lead_id` and `country_id` hidden inputs, the option values ("Yes"/"No"; "1"/"0" in finalize; the province, status and SIM strings) and the file input names and `accept`.

**Produced differently:**

1. **`phone_number`.** A country-code picker sits beside the number. It follows "Country of residence" (India +91, Nepal +977) until the user changes it. The hidden `phone_number` carries `"+91 98765 43210"`, which matches the old label "with country code".
2. **`consent`** is a checkbox with `value="Confirmed"`. The POST is the same as the old select.
3. **Student GIC and Chequing are one form** (`#form-banking`). Their different questions live in two step sections. The section that isn't in use has its controls `disabled`, so they aren't posted. `banking_form_type` is set from the step 1 choice.
4. **Conditional questions** use `data-show-if="name=value"`. A hidden question's controls are disabled and not posted. For example, Chequing posts `expected_arrival` only when `already_in_canada=No`, and `landed_arrival_date` only when it's `Yes`.
5. **`sim_dispatch_mode`** (finalize) is a hidden input derived from `sim_option`: "Physical SIM (Available with Agency)" gives `agency`, "Physical SIM" (home delivery) gives `home`, and eSIM or an existing SIM gives empty.
6. **Mobile plan setup** (`sim_type`, `eid_imei`, `preferred_activation`, `telecom_carrier_plan`) is one section. Its controls use the HTML `form=""` attribute: `form-profile` for Telecom only, `form-banking` for Telecom + Banking. This replaces `prepareBankingApplication()` copying values between forms. For Telecom + Banking, the `selected_plan_*` inputs inside `#form-banking` (`data-combined`) are switched on.
7. **`destination`** is a hidden input (`Canada`) instead of a read-only text box.
8. **UI-only radios** (`country_choice`, `journey_choice`, `plan_choice`, `bmo_service_radio`) sit outside every form and are never posted. They fill the hidden `selected_*` inputs, as before.

**Keep from the live script:** the finalize form's inline base64 upload step (`*_inline_base64` / `_name` / `_type`). The prototype doesn't run it. In production, put it back in `submitFlow()` where the comment says so.

---

## 3. Moving it into Blade

- **Server values:** everything in the `DATA` object at the top of the script, plus every `<!-- BLADE: -->` comment. That's the partner name and contact, countries, the journeys enabled for the partner, the plans (today's `/plans` partial), provinces, dial codes, upload limits, `@csrf`, `submission_key` and `country_id`.
  - The plans can stay as the AJAX partial. Render each plan with the `planCard()` markup instead of the old `.plan-card`.
- **Switch the prototype off:**
  - Set `PROTOTYPE = false`.
  - Delete the dark `.proto` strip and the `MOCK_ADDRESSES` list. Autocomplete then calls `/address-autocomplete` with the same parameters as today.
  - Delete `demoFill()`.
  - Keep the `?step=` handling: the server can use it in place of `initialStep`.
- **Telecom "Save and continue":** in production this posts `#form-profile`. The server returns the page with `lead_id` filled, as it does now. On load, open the `arrival-sim` step when `lead_id` has a value (one line in the boot block).
- **Labels inside the fields:** the script handles them, so no markup is needed.
  - It adds `float` to each text field, and keeps `is-empty` up to date as the value changes.
  - `fitLabels()` keeps a label at the top when it is too long to sit in the middle, and lets it wrap to two lines on narrow phones.
  - Values the server fills in show correctly, because `syncFloats()` runs on load.
- **Bootstrap is no longer needed** on this page. The CSS is self-contained and uses Plus Jakarta Sans from Google Fonts.
- **v3 script additions:**
  - `STEP_SHORT` holds the tracker's short step names.
  - `body[data-at]` holds the current step, so CSS can hide the chips on the first and last screens.
  - `burst()` runs the confetti on submit.
  - `is-ok` on a field shows its tick. The Bootstrap JS drove the plan modal and the plan-length tabs. The modal is now a native `<dialog>`, and the tabs are plain buttons.
- **Not in the prototype:** the non-Canada profile fields (first and last name, phone model, home address with PIN autocomplete). This partner only has Canada. The same field, grid and autocomplete components cover them.

---

## 4. Checked

All checks were run in headless Chromium on 15 Dec 2026.

- **Widths:** 1440, 1024, 768, 390 and 320. No sideways scroll and no console errors at any width. No field label is cut off, in any step (re-checked after the Apple-style restyle).
- **Full Student GIC run:**
  - empty submit gives 7 errors, with focus on the first field
  - a wrong email is caught
  - Nepal switches the phone code to +977
  - a 2.2 MB file is rejected, with its message under the tile
  - a bad PAN is caught
  - review, then submit, then the confirmation screen
  - the posted payload matches the live field names (checked with `FormData`)
- **Conditional paths:**
  - Chequing: "already in Canada?" switches between the two dates
  - SIM home delivery, then "No" to same-as-home, shows the dispatch address
  - Telecom + Banking: the SIM fields join `#form-banking`, with 6 steps
- **Accessibility:**
  - visible labels and legends on every field
  - `aria-invalid`, and errors linked through `aria-describedby`
  - focus moves to each new step's heading
  - keyboard works throughout, including address suggestions with the arrow keys
  - 44 px tap targets, 16 px input text (no zoom on iPhone), and `prefers-reduced-motion` respected
- **Not checked:** real Safari and iOS, and a real POST to the server.

---

## 5. Open questions for the client

1. **The "Success! Security Verification Passed · Cloudflare Protected" box is hard-coded.** No Cloudflare script runs on the page, so it tells applicants a check passed that never ran. The redesign removes it. If bot protection is wanted, add a real Cloudflare Turnstile widget on the last step; the slot is marked in the markup.
2. **Consent "I agree and confirm": agree to what?** There's no statement or terms link. We need the consent wording.
3. **BMO NewStart and the Student GIC.** The plan's own note says NewStart is generally for permanent residents and foreign workers, but the card is the gate into the Student GIC path. Is it the right plan to show students?
4. **"Contact Anjan Banerji" gives no way to contact him.** Please supply an email, phone or WhatsApp to add to Help.
5. **Documents are optional on the live form.** Confirm, or make them required.
6. **"Branch Name / Processing Location" is required.** Who fills it, the applicant or the partner? If it's the partner, the link could pre-fill it.
7. **Telecom, "Same address as home in your country?"** The Canada KYC step never asks for a home address, so "Yes" points at nothing.
8. **Telecom + Banking:** the "Banking extra details" (funding country, expected initial funding, GIC interest) can't be submitted on the live page, because that section hides as soon as the banking form opens. Left out of the prototype. Are they needed?
9. **Plan note copy:** "Telus include…" and "including Indian and the USA" (should read "India"). The same note repeats on all three telecom cards. Kept word for word.
10. **"Core KYC + additional BMO banking details."** is internal wording for an applicant. Kept word for word; worth a plainer line.

---

## 6. Copy changes (for the client to approve)

Client copy is kept word for word except these:

| Was | Now | Why |
|---|---|---|
| Welcome Aether Connect Digital / Contact Name: Anjan Banerji | Top bar: "Pre-arrival application, via Aether Connect Digital". Footer: "Applying through Aether Connect Digital · Contact: Anjan Banerji" | The applicant reads this, not the partner |
| Secure submission: Your data is protected while your pre-arrival application is submitted. | Now only in Help, no longer beside the form | Keeps the form quiet. The wording is unchanged |
| Phone number with country code | Phone number (code picker beside it) | The code is its own control |
| Passport Front Page, Passport Back Page, PAN Card, VISA | Passport front page, Passport back page, PAN card, Visa | Sentence case. "VISA" reads as the card brand |
| Arrival date in Canada, if already landed | Arrival date in Canada | It only shows after "Yes, already in Canada" |
| Enter EID/IMEI (Optional) | EID/IMEI (optional) | Label, not an instruction |
| Expected Visa Receipt Date | Expected visa receipt date | Sentence case |
| Consent (dropdown: I agree and confirm) | Consent: ☐ I agree and confirm | Checkbox |
| Physical SIM (Available with Agency) / (Home Delivery) | Card title "Physical SIM", second line "Available with Agency" / "Home Delivery" | Same words, split |
| `alert()`: Please select a plan / BMO Banking Service before continuing. | The same sentences, shown inline | No pop-ups |
| * Required fields | Optional fields marked "(optional)" | Most fields are required, so marking the few optional ones is quieter |

- **Removed:**
  - "The platform creates one lead/customer record…": an internal note shown to applicants
  - the fake security box (question 1)
  - "Choose a plan card above, then continue with the form."
- **New lines (ours):**
  - the one-line intro under each step heading
  - the PAN hint "10 characters: 5 letters, 4 numbers, 1 letter."
  - the EID hint "On most phones: Settings, then About."
  - "Start typing and pick your address to fill the rest."
  - the SIM type lines "A SIM card for your phone" and "A digital SIM, on a phone that supports it"
  - the eSIM line "On a phone that supports eSIM"
  - the confirmation screen text
  - the footnote "Your answers stay in this browser tab until you submit…"
  - (demo only) the Telecom only and Telecom + Banking descriptions
