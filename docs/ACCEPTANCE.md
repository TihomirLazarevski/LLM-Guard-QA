# Client acceptance checklist

- [ ] Install dependencies in approved environment; run all 17 tests.
- [ ] Launch Windows GUI; verify readability, resizing and navigation.
- [ ] Run clean mock: 10 PASS, 10 REVIEW; faulty mock: 20 FAIL.
- [ ] Edit suite, validate duplicate IDs, save and reopen.
- [ ] Export all five formats; inspect PDF and JUnit; verify raw responses omitted by default.
- [ ] Restart and verify history; compare two exported JSON runs.
- [ ] Verify CI and Windows build; test unsigned executable according to local policy.
- [ ] Validate Docker CLI and each authorized provider separately using synthetic inputs.
- [ ] Review semantic evaluation limitations with client; define human review process.
