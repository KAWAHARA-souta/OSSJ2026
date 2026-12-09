# Case3: Attestation Generation Adoption for Hermetic Build

Link Attestation Generation Adoption for Hermetic Build

## How to generate Attestation

Hermetic Build is a mock geature to build package with `Hermetic` Environment.
Please see [here](https://rpm-software-management.github.io/mock/feature-hermetic-builds) detail.

Following three steps:

1. Read the BuildRequires infomation and put that into `buildroot_lock.json` file.

```
$ mock -r fedora-45-x86_64 --calculate-build-dependencies --enable-plugin=attest_link python-in-toto-attestation-0.9.3-1.fc45.src.rpm 
```

In this step, build step won't executed.
mock only runs BuildRequires detection steps, and put that into `buildroot_lock.json`

2. Create Local Repo with `buildroot_lock.json`

```
$ mock-hermetic-repo --lockfile </path/to>/buildroot_lock.json --output-repo _mock/hermetic-localrepo
```

By running this command, you can create localrepo under `_mock/hermetic-localrepo`.
All of BuildRequires packages can be available from local repo, and this localrepo will be used next Hermetic Build step.

3. Hermetic Build step to build package within Hermetic Environment

```
$ mock --enable-plugin=attest_link --hermetic-build </path/to/>buildroot_lock.json _mock/hermetic-localrepo python-in-toto-attestation-0.9.3-1.fc45.src.rpm
```

In this step, mock doesn't run BuildRequires detection step. Create Build Environment with `buildroot_lock.json` and localrepo created in step2.
That is why this called `Hermetic`. Hermetic Build ensure the Build Environment is built by only with `buildroot_lock.json` and localrepo.

## Attestations and Artifacts

There are two Link Attestations.
One of them is created in step1, The other one is created in step3.
You can see those [here](./attestations)

You can see the Build Artifacts [here](./artifacts) includeing `buildroot_lock.json`

Note That, I added the prefix `1st-` or `3rd-` to each Attestations and Artifacts

## What we can(would) do with Link Attestation for hermetic build

In this case, we can ensure that the `buildroot_lock.json` created 1st-step was actually used in 3rd-step.

First, I'd like to confirm the hash value of `buildroot_lock.json` generated in 1st-step.
Please see [1st-python-in-toto-attestation-0.9.3-1.fc45.link.statement.json](attestations/1st-python-in-toto-attestation-0.9.3-1.fc45.link.statement.json)

`buildroot_lock.json` was recorded in `predicate.byproducts` section.
```
  "predicate": {
    "byproducts": [
      {
        "name": "buildroot_lock.json",
        "digest": {
          "sha256": "d2a288381d5aaa02f456f5335bacf63d83fdbd8cbb4151db413b36ca4b15705d"
        }
      }
    ],
```

Then, we can ensure that `buildroot_lock.json` was used for 3rd-step.
Please see [3rd-python-in-toto-attestation-0.9.3-1.fc45.link.statement.json](attestations/3rd-python-in-toto-attestation-0.9.3-1.fc45.link.statement.json)

In 3rd-step, `buildroot_lock.json` was a input of this build step.
So, that was recorded in `predicate.materials` section.
```
  "predicate": {
    "materials": [
      {
        "name": "python-in-toto-attestation-0.9.3-1.fc45.src.rpm",
        "digest": {
          "sha256": "2b9e53d65d721c5446b4662812e54aa4345cbb5949c44f36f058806d1d661c61"
        },
        "annotations": {
          "role": "source"
        }
      },
      {
        "name": "buildroot_lock.json",
        "digest": {
          "sha256": "d2a288381d5aaa02f456f5335bacf63d83fdbd8cbb4151db413b36ca4b15705d"
        },
        "annotations": {
          "role": "lockfile"
        }
      },
```

So, we can finally ensure that the 3rd-step build used `buildroot_lock.json` generated in 1st-step.
Note That, using same `buildroot_lock.json` means, The Build Environment is same.

