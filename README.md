# USCIS & Small Claims Chat Evidence Kit (Zero-Upload CLI + Checklist)

A lightweight, zero-dependency Python 3 utility and practical filing checklist for inspecting raw **WhatsApp `.zip` / `_chat.txt`** and **SMS `.csv`** exports before compiling immigration (Form I-130, K-1, UK Spouse Visa) or small claims court PDF exhibits.

Runs **100% locally** on your machine—zero network calls, zero third-party packages.

> Need a formatted, Bates-numbered PDF with inline `.zip` photos, automatic SSN/card redaction, and an under-12 MB USCIS monthly continuity chart without touching Python? Try the browser-local web workbench at **[ProofExhibit](https://proofexhibit.com)** (also 100% local in browser RAM, free 3-page preview & free [12 MB portal limit estimator](https://proofexhibit.com/whatsapp-export-page-limit-checker/)).

---

## Why This Kit Exists

1. **myUSCIS caps single PDF uploads at 12 MB** (and UK VFS Global / TLScontact portals often enforce even tighter caps). Dumping 3 years of raw WhatsApp chats into a naive PDF routinely generates 300–600 pages and fails portal upload.
2. **Cropped phone screenshots get challenged in small claims hearings** because they hide full calendar dates, omit surrounding context, and lack sequential page/line citations.
3. **Intimate relationship or legal chats should never be uploaded to third-party cloud converters** just to count pages or compute a file checksum.

---

## Quick Usage

```bash
python3 whatsapp_estimator.py path/to/WhatsApp-Chat.zip
# or on a plain text export:
python3 whatsapp_estimator.py path/to/_chat.txt
```

What it prints locally:
- **SHA-256 integrity hash** of your untouched source archive
- **Total parsed messages**, date span, and **active months covered**
- **Participant breakdown** (message counts per sender)
- **Inline media count** (JPEG/PNG/WebP photos, `.opus` voice notes, omitted placeholders)
- **Estimated PDF page count & portal size verdict** (USCIS 12 MB / UK 5 MB thresholds)
- **PII pre-flight alert** (flags unmasked SSN or payment-card digit patterns before you export)

---

## Filing Checklists

### Form I-130 / K-1 / Spousal Visa Communication Evidence
- [ ] Export chat from WhatsApp using **Attach Media** (`.zip`) if you want visit/wedding photos alongside timestamps.
- [ ] Aim for a **10–20 page chronological continuity sample** (2–4 meaningful exchanges per active month) rather than an unindexed 400-page dump.
- [ ] Include a **Page 1 Summary Sheet** showing total message count, date range, and active months covered.
- [ ] Redact unrelated bank account digits, SSNs, or passport numbers before exporting.
- [ ] Verify final PDF stays strictly below **12.0 MB** (USCIS) or **5.0 MB** (VFS Global / TLScontact).

### Small Claims / Landlord-Tenant / Family Court Exhibits
- [ ] Keep the original, untouched `.zip` or `_chat.txt` archive alongside your printed PDF and record its **SHA-256 checksum**.
- [ ] Use **chronological order** (oldest to newest) with full timestamps and sequential line/page numbering (`EXHIBIT A · PAGE 001 OF 018`).
- [ ] Bring your physical phone to the hearing in case authenticity is questioned.
- [ ] Check whether your local court requires **US Letter (8.5 × 11 in)** or **A4**.

---

## Related Local Browser Tools
- [WhatsApp Chat to PDF Converter (Local in Browser)](https://proofexhibit.com/)
- [USCIS `<12 MB` Relationship Timeline PDF Builder](https://proofexhibit.com/whatsapp-chat-for-uscis-immigration/)
- [Court-Ready Bates & SHA-256 Transcript Formatter](https://proofexhibit.com/export-whatsapp-chat-for-court/)
- [SMS / iMessage `.csv` to Court Exhibit PDF](https://proofexhibit.com/text-messages-to-pdf-for-court/)

## License
MIT
