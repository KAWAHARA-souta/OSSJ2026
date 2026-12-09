# Case1: Attestation Generation for single package build

The most Simple Example, Attestation Generation for single package build

## How to generate Attestation

```
$ mock -r fedora-45-x86_64 --rebuild --enable-plugin=attest_link python-in-toto-attestation-0.9.3-1.fc45.src.rpm
```

`/var/lib/mock/fedora-45-x86_64/result/python-in-toto-attestation-0.9.3-1.fc45.link.statement.json` is the generated Link Attestation
You can see the that [here](./attestations/python-in-toto-attestation-0.9.3-1.fc45.link.statement.json)

Build Artifacts are stored `/var/lib/mock/fedora-45-x86_64/result/`
You can see the Build Artifacts [here](./artifacts)

## What we can(would) do with Link Attestation for single package build

Will be shown in [case2](../case2/README.md) or [case3](../case3/README.md)


