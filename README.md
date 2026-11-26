# operate-security-test

A deliberately insecure, throwaway repository for testing Operate's GitHub Security Monitoring agent. Nothing in it is real or used anywhere:

- GitHub Actions is turned off for this repository, so none of its workflows ever runs.
- The libraries in `requirements.txt` are old versions, picked for their known security holes.
- `config/deploy-key.pem` is a key generated for this test only. It opens nothing.
- The code scanning alerts come from a hand-written test file, not a real scanner.

It will be deleted once testing is done.
