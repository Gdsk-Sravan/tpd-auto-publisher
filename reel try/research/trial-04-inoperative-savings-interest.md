# Reel Try — Trial 04: Inoperative savings account interest

**Run date / sources checked:** 6 December 2026  
**Category:** 01 — Banking & Credit  
**Subcategory:** Savings accounts / inoperative accounts  
**Rotation:** State history was incomplete. Per the fallback rule, this run begins at Category 1. Known prior Category 1 subjects (DICGC joint-account name order and bank nomination) were avoided. This run is the first verified dated entry after state initialisation.  
**Named subject:** Indian savings accounts classified as inoperative under RBI instructions.  
**Audience question:** If a savings account becomes inoperative because the customer hasn't used it, does interest stop — and can the interest credit itself keep the account active?  
**Central discovery:** Savings-account interest must continue to be credited regularly even when the account is inoperative, but the interest credit is a bank-induced transaction, not a customer-induced transaction; it therefore does not itself prevent inoperative classification.

## Why this qualifies
The common assumption is that no activity means no interest or that any credit entry keeps the account active. RBI's rule distinguishes customer-induced from bank-induced transactions: savings interest is explicitly listed as bank-induced. That distinction affects account status while interest continues.

## Scope and caveats
- Applies to savings accounts under the cited RBI commercial-bank directions; do not generalise the exact wording to every deposit product or every type of bank without checking the applicable direction.
- RBI defines an inoperative savings/current account as one with no customer-induced transactions for over two years.
- Bank-induced savings interest is not a customer-induced transaction for this classification.
- The account balance remains in the account; the rule is not a promise of unrestricted withdrawals. Debit operations require the prescribed reactivation process.
- An inoperative account is not the same as an unclaimed deposit transferred to the DEA Fund; the latter generally involves 10 years of unclaimed balance.
- Do not imply the customer should leave an account unused. Recommend checking status and updating KYC through official bank channels.

## Claim ledger
| ID | Claim | Classification | Primary location | Evidence |
|---|---|---|---|---|
| C1 | A savings/current account becomes inoperative when there are no customer-induced transactions for over two years. | Verified fact | Definition | RBI 2024 Revised Instructions, definition of inoperative account. |
| C2 | Savings-account interest is a bank-induced transaction. | Verified fact | Hidden mechanism | RBI 2024 Revised Instructions, Annex I. |
| C3 | Interest on savings accounts must be credited regularly whether the account is operative or not. | Verified fact | Main reveal | RBI 2024 Revised Instructions, para 7; RBI Commercial Banks Directions 2025 updated 1 Apr 2026, para 208. |
| C4 | Interest credit alone does not count as customer-induced activity to prevent inoperative classification. | Verified interpretation of the definitions | Main reveal | C1 + C2; explicitly distinguishes bank-induced from customer-induced transactions. |
| C5 | No charge may be levied for activating an inoperative account. | Verified fact | Practical rights | RBI 2024 Revised Instructions, para 8.2; current directions para 210. |
| C6 | No penal charge for non-maintenance of minimum balance may be levied on an account classified as inoperative. | Verified fact | Practical rights | RBI 2024 Revised Instructions, para 8.1; current directions para 209. |
| C7 | Banks must process activation requests within three working days after receipt of a complete application. | Verified fact | Action | RBI 2024 Revised Instructions, para 6.4; current directions para 207. |
| C8 | The RBI 2025 amendment permits KYC updation for activation through all branches, including non-home branches, and asks banks to endeavour to provide V-CIP; authorised business correspondents may also be used under the KYC Direction. | Verified fact | Action | RBI Amendment 2025. |

## Calculation verification
No derived monetary or percentage calculation is needed for the central discovery. No illustrative balance/interest example will be presented, avoiding an invented rate or hypothetical yield. The only time threshold used is a directly stated RBI rule: **over two years** without customer-induced transactions. It is quoted from the primary rule, not calculated.

## Sources — all checked 6 December 2026
1. **Reserve Bank of India (primary regulator)** — *Inoperative Accounts / Unclaimed Deposits in Banks — Revised Instructions*, Circular RBI/2023-24/105, 1 January 2024; effective 1 April 2024. Definitions at para 1; interest at para 7; charges at para 8; Annex I lists savings interest as a bank-induced transaction. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12589
2. **Reserve Bank of India (current consolidated directions)** — *Reserve Bank of India (Commercial Banks – Responsible Business Conduct) Directions, 2025*, updated 1 April 2026; paras 208–210 require regular savings interest, prohibit penal minimum-balance charges on inoperative accounts and prohibit activation charges. https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140
3. **Reserve Bank of India, Financial Inclusion & Development Department** — *Financial Awareness Messages (FAME)*, Fourth Edition, February 2024; Message 5, Inoperative Accounts. Confirms savings interest continues irrespective of operative status and no activation charge. https://www.rbi.org.in/commonperson/images/FAME202426022024.pdf
4. **Ministry of Finance, Government of India** — Rajya Sabha Unstarred Question 1835, *Mass Freezing of Dormant Bank Accounts*, answered 16 December 2025; explains the over-two-year test, customer-induced transactions and activation process. https://sansad.in/getFile/annex/269/AU1835_IsikjN.pdf?source=pqars
5. **ICICI Bank** — *Savings Account FAQs*, accessed 6 December 2026; states dormant savings balances continue to earn interest and credit transactions such as interest remain allowed. Bank-specific customer guidance; RBI remains controlling for the general rule. https://www.icici.bank.in/personal-banking/accounts/savings-account/savings-account-faqs
6. **State Bank of India** — *Policy on Depositors' Rights*, version 7.0, 12 May 2026; describes KYC-based activation, no activation charges and no penal minimum-balance charges for inoperative accounts. https://sbi.bank.in/documents/53471/263971/12052026_Policy%2Bon%2BDepositors%2BRights%2Bversion%2B7.0.pdf/202192d7-3d17-5fe8-d314-cd180efb48d8?download=true&t=1778571575029&version=1.0
7. **Central Bank of India** — *Policy on Bank Deposits 2024–25*, 2024; reproduces the RBI instructions on interest, activation timelines and charges. https://centralbankofindia.co.in/sites/default/files/2025-01/12.02.2024%20final%20cbi%20dep-policy-2024-25.pdf

**Independence note:** Seven source records across five publisher families: RBI, Ministry of Finance, ICICI Bank, State Bank of India and Central Bank of India. The central claim is anchored in the regulator's circular and current consolidated directions; other publishers provide independent corroboration/customer explanation. RBI documents are not counted as separate independent publishers.

## Storyboard and asset plan
1. Hook — woman reviewing an unused passbook; visible question: “Unused account? Interest still continues?”
2. Assumption — closed dusty passbook and inactive switch visual; show common assumption without presenting it as fact.
3. Rule — two-year calendar / account inactivity clock; show threshold as “over 2 years”.
4. Hidden mechanism — two distinct transaction paths: customer action vs bank interest credit; interest goes into account but does not reset customer-activity clock.
5. Main reveal — savings balance with regular interest credit continuing while activity clock reaches inoperative status.
6. Rights — three pictorial symbols: interest continues, no activation fee, no penal minimum-balance charge while classified inoperative.
7. Action — KYC checklist / bank branch / video-KYC phone metaphor; mention three-working-day processing after complete application.
8. BEYOND MERIT ANALYSIS — “Your balance can keep earning interest while the account is still marked inoperative. Interest credit is not a substitute for customer activity.” Action: verify status and reactivate using official bank channels.

## Fact placement / duplicate control
- Two-year rule appears once in the rule beat.
- Bank-induced vs customer-induced distinction appears once in the mechanism reveal.
- Interest continues appears once as central discovery and once in final BM analysis only as a distinct consequence.
- Activation rights and timeline appear in the action beat.
- No fee/rate/price requiring a separate as-of value. All regulatory/current-status copy carries “Rules checked 6 Dec 2026”.

## Draft compliance
Educational only, not financial advice. No advice to leave accounts inactive. Do not conflate inoperative status with 10-year unclaimed-deposit transfer. No fabricated interest rates, balance examples or claim of a guaranteed interest amount.
