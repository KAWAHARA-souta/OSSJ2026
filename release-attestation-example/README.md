# Example of Release Attestation 

You can generate Release Attestation by enabling `attest_release` plugin.

## How to generate Release Attestation

```
$ mock -r fedora-45-x86_64 --rebuild --enable-plugin=attest_release python-in-toto-attestation-0.9.3-1.fc45.src.rpm
```

`/var/lib/mock/fedora-45-x86_64/result/python-in-toto-attestation-0.9.3-1.fc45.release.statement.json` is the generated Release Attestation.
You can see the that [here](./attestations/python-in-toto-attestation-0.9.3-1.fc45.release.statement.json)

Build Artifacts are stored `/var/lib/mock/fedora-45-x86_64/result/`
You can see the Build Artifacts [here](./artifacts)


## What we can(would) do with Release Attestation

Release Attestation has set of artifact name and hash value.
So you can verify artifacts by using Release Attestation.

```
$ sha256sum artifacts/*.rpm
$ jq -r '.subject[] | "\(.digest.sha256)  \(.name)"' attestations/python-in-toto-attestation-0.9.3-1.fc45.release.statement.json
```


