# Sources

## Law and rates

| Topic | Source |
|---|---|
| Brackets history, credit points | [Kol Zchut — מדרגות מס הכנסה נתוני עבר](https://www.kolzchut.org.il/he/מדרגות_מס_הכנסה_-_נתוני_עבר) |
| 2025 surtax and the 2% capital surtax | [Tax Authority instruction 5/2025](https://www.gov.il/BlobFolder/policy/inst-05-2025/he/IncomeTax_inst-05-2025.pdf) |
| 2025 capital surtax — tested on capital income alone | [Ferraro Avital — מס יסף 2025](https://ferraro-avital.co.il/blog/mas-yasaf-2025/), [Levkovich CPA](https://levkovich-cpa.co.il/%D7%9E%D7%A1-%D7%99%D7%A1%D7%A3-%D7%9E%D7%A9%D7%A0%D7%AA-2025-%D7%95%D7%94%D7%99%D7%9C%D7%9A/) |
| 2025 freeze (2025–2027) | [Bizportal](https://www.bizportal.co.il/general/news/article/20014029), [ICE](https://www.ice.co.il/consumerism/news/article/1042580) |
| 2026 bracket widening | [Bizportal](https://www.bizportal.co.il/guides/news/article/20041445), [Maariv](https://www.maariv.co.il/economy/israel/article-1296704), [Knesset Finance Committee doc](https://fs.knesset.gov.il/globaldocs/MMM/a4622f6b-9905-f111-a13e-005056aa7c52/2_a4622f6b-9905-f111-a13e-005056aa7c52_11_21431.pdf), [Capitax](https://www.capitax.co.il/Attachments/15042026.pdf) |

## Ground truth

- Author's filed expected assessments (השומה הצפויה) and detail appendices (נספח פרוטים) for 2023, 2024, 2025 — private, used only as the oracle. Two rules were derived from them and confirmed in law: pooled foreign tax credit cap; section 29 foreign-loss ordering. The accountant-fee deduction appears in the appendix as "ניכוי שכ"ט רו"ח".

## Tools

- [Harbor](https://github.com/harbor-framework/harbor) 0.27 — tasks, verifier, `claude-code` agent, `--skill`, oracle/nop agents.
- Claude Code 2.1, Claude 5.5 models via AWS Bedrock (`us.anthropic.claude-{haiku,sonnet,opus}-5-5`).
