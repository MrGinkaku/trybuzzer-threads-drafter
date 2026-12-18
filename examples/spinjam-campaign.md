# Fixture: SPinjam Podcast (Suara Berkelas) - Threads Campaign
Profile: `spinjam-campaign.profile.json`. Test fixture only.

**Reward:** CPM Rp5.000 | min 5.000 | max 500.000 | claim within H+7
**Objective:** financial education; loans are a tool, make people smarter before they borrow, not pushed to borrow.
**Hard rules:** pick at least one keyword and write it literally in lowercase: `spinjam`, `pinjaman`, `podcast suara berkelas`, or the YouTube link; choose a Threads topic (Spin Jam / Pin Jol / Pinjaman / Finance); max 5 hashtags (brief lists #SuaraBerkelas #SPinjam #JelasTanpaJebakan #Podcast #Edukasi).
**Visual:** optional; screenshot of interesting moments only, no full video.
**Timestamps (from brief only):** e.g. neutral-instrument myth 21:21-22:15.4 and 22:34.3-22:56; 30% installment cap 27:15-27:35.8; productive debt can still hurt 23:01-24:28; loan cost structure 27:53-28:20; record all debts 32:45.8-33:37; consumptive debt <=15% 35:50-36:41.
**UNKNOWN:** whether all five hashtags are mandatory; the brief says "include all required hashtags" but marks none (S-13 asks the user).

## Sample validated option: "Purpose, not the loan" (angle: contrarian perspective)
```
pinjaman itu bukan musuh, sebenernya. yang bikin beda itu tujuannya: produktif kalau ada nilai baliknya, konsumtif kalau habis dipakai doang. nonton podcast Suara Berkelas bikin gue mikir ulang soal ini. kalian biasanya mikir apa sebelum minjem?

#SuaraBerkelas #SPinjam #JelasTanpaJebakan
```
Validator: text PASS (literal lowercase `pinjaman`; hashtags in brief list). Pending: S-10..S-13. Visual OPTIONAL: screenshot from 21:21-22:15.4 if the user watched it and wants one.
Note: `#SPinjam` does not count as keyword `spinjam` (hashtags are stripped before keyword matching). If you cite 30% or 15%, the validator raises a WARNING to verify against the listed timestamps.
