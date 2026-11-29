# Academic audit recovery

Source archive SHA-256: af222a59693ebf526d8db637b9c7e291b802868ffae5d529d614cc81b7d12cca.

The recovery imports the 30 chapter and eight appendix manuscripts, source assets, build changes, source ledger, missing test files and academic audit evidence. Existing official task ledgers, workflows and quality-gate files remain byte-identical to feature/chapter-01. Earlier audit files that differ from the base are retained separately under audits/academic-autonomous/recovery-import. Generated site files inherited from the base are historical. Build the current site from these sources when needed.

The final archived development gate reports a Chapter 20 width of 856 pixels at a 768-pixel viewport. The integration gate reports incomplete official prerequisites. The archive contains 152 generic viewport results and separate unit evidence. This commit records recovery without rerunning academic or regression work.

The original cumulative archive, generated site output and checkpoint ZIPs remain in the isolated workspace. See academic-audit/RESUME.md for the recovery record.
