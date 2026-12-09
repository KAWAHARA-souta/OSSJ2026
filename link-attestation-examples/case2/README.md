# Case2: Attestation Generation for multi packages build with --chain

Link Attestation Generation for multi packages build with --chain

## How to generate Attestation

```
$ mock -r fedora-45-x86_64 --chain --enable-plugin=attest_link python-in-toto-attestation-0.9.3-1.fc45.src.rpm mock-attest-0.1.0-1.fc45.src.rpm --localrepo ./_mock/chain-localrepo
```

These two Link Attestations are generated:
- `python-in-toto-attestation-0.9.3-1.fc45.link.statement.json` is the attestation for python3-in-toto-attestation-0.9.3-1.fc45.rpm
- `mock-attest-0.1.0-1.fc45.link.statement.json` is the attestation for mock-attest-0.1.0-1.fc45.rpm
You can see those [here](./attestations)

Build Artifacts are stored under `${PWD}/_mock/chain-localrepo/results/fedora-45-x86_64/`
You can see the Build Artifacts [here](./artifacts)

## What we can(would) do with Link Attestation for multi package build with --chain

`--chain` option is the build switch for Chain Build.
In this Chain Build, you can build Library package and Application package at one time.
First, mock would build the Library package, then mock would build the Application package with the Library package mock built earlier.

And with Link Attestation, we can verify the Library package you built in the earlier step of Chain Build is actually used for Application package build.

In This example, `mock-attest` is a Application using `python-in-toto-attestation` Library.


First, Please see [python-in-toto-attestation-0.9.3-1.fc45.link.statement.json](attestations/python-in-toto-attestation-0.9.3-1.fc45.link.statement.json)
`subject` sections show the build artifacts
```
  "subject": [
    {
      "name": "python3-in-toto-attestation-0.9.3-1.fc45.noarch.rpm",
      "digest": {
        "sha256": "6f7ec38dd73d91c3343dfe4ee98edf0f37723068fe29356701615299e8269ca0"
      }
    },
    {
      "name": "python-in-toto-attestation-0.9.3-1.fc45.src.rpm",
      "digest": {
        "sha256": "870613debf83711c442419f8aa16906200266b2e249f4302458977973d076009"
      }
    }
```
The hash value of python3-in-toto-attestation-0.9.3-1.fc45.noarch.rpm is `6f7ec38dd73d91c3343dfe4ee98edf0f37723068fe29356701615299e8269ca0`


Then, Please see [mock-attest-0.1.0-1.fc45.link.statement.json](./attestations/mock-attest-0.1.0-1.fc45.link.statement.json)

In the `predicate.materials` field, we can see the materials of this build.
"role" indicates the type of each material, `"role": "source"` means the material is sourcecode(=srpm).
```
  "predicate": {
    "command": [],
    "materials": [
      {
        "digest": {
          "sha256": "98e3e3532dbfbe88a1cf70898c253271ecd933101cf9476c93c937b1ddcff602"
        },
        "annotations": {
          "role": "source"
        },
        "name": "mock-attest-0.1.0-1.fc45.src.rpm"
      },
```

`"role": "resolvedDependency"` means the material was used as BuildRequires.
`"fromRepo": fedora` means this package came from fedora repository.
```
      {
        "digest": {
          "sha256": "e80b03dec2ffc525d92e8700ca9667d143db818117e99623db0a310067f9795a",
          "sha512": "9b366aea140db9a3c696fb2767a9f134f7d136d9d79cc1f07e80d5f232fcccb7b380a5ca97db494f5ba58058d6efd48f1e319323dd04d38994ac89bcb7e9a905"
        },
        "annotations": {
          "role": "resolvedDependency",
          "fromRepo": "fedora"
        },
        "name": "R-srpm-macros-1.3.7-3.fc45.noarch.rpm"
      },
```

So, Let's take a look where python3-in-toto-attestation came from.
`"fromRepo": local_build_repo` means this package came from local.
And the hash value is identical to what we confirmed from [python-in-toto-attestation-0.9.3-1.fc45.link.statement.json](attestations/python-in-toto-attestation-0.9.3-1.fc45.link.statement.json).
```
      {
        "digest": {
          "sha256": "6f7ec38dd73d91c3343dfe4ee98edf0f37723068fe29356701615299e8269ca0",
          "sha512": "83b4269c9d9446f7bf131b3d897264a6706a2121c4d5c9866c499ea33fb6b8f38448df36076b2a9e58bb00ee68de9e920d3b651ce9686d103bb2ea30fa5d139d"
        },
        "annotations": {
          "role": "resolvedDependency",
          "fromRepo": "local_build_repo"
        },
        "name": "python3-in-toto-attestation-0.9.3-1.fc45.noarch.rpm"
      },
```

So, we can finally ensure `mock-attest` is built with `python-in-toto-attestation`, and both are built at same mock build execution.

