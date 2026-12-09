# Example of SLSA Provenance

You can generate SLSA Provenance by enabling `attest_slsa_prov` plugin.

## How to generate SLSA Provenance

```
$ mock -r fedora-45-x86_64 --rebuild --enable-plugin=attest_slsa_prov python-in-toto-attestation-0.9.3-1.fc45.src.rpm
```

`/var/lib/mock/fedora-45-x86_64/result/python-in-toto-attestation-0.9.3-1.fc45.slsa-provenance.statement.json` is the generated SLSA Provenance
You can see the that [here](./attestations/python-in-toto-attestation-0.9.3-1.fc45.slsa-provenance.statement.json)

Build Artifacts are stored `/var/lib/mock/fedora-45-x86_64/result/`
You can see the Build Artifacts [here](./artifacts)


## Expected Additional work on your CI/CD

In fact, the Generated [python-in-toto-attestation-0.9.3-1.fc45.slsa-provenance.statement.json](./attestations/python-in-toto-attestation-0.9.3-1.fc45.slsa-provenance.statement.json) lacks a paticlar field which depends on CI/CD.

```
  "predicate": {
    "runDetails": {
      "builder": {
          "id": ""
      }
    },
```

Please put job or builder `id` into above field in your CI/CD pipeline.

