#!/usr/bin/python3
import argparse
import json

from cryptography.hazmat.primitives.serialization import load_pem_private_key
from securesystemslib.dsse import Envelope
from securesystemslib.signer import CryptoSigner

PAYLOAD_TYPE = "application/vnd.in-toto+json"


def parse_args():
    p = argparse.ArgumentParser(description="Sign an in-toto Statement into a DSSE envelope")
    p.add_argument("statement", help="path to *.statement.json")
    p.add_argument("-k", "--key", required=True, help="private key (PEM)")
    p.add_argument("-o", "--output", help="output path (default: stdout)")
    return p.parse_args()

def load_signer(path):
    with open(path, "rb") as f:
        priv = load_pem_private_key(f.read(), password=None)
    return CryptoSigner(priv)

def main():
    args = parse_args()
    with open(args.statement, "rb") as f:
        payload = f.read()
    json.loads(payload)  # kick broken json

    signer = load_signer(args.key)
    env = Envelope(payload=payload, payload_type=PAYLOAD_TYPE, signatures={})
    env.sign(signer)

    out = json.dumps(env.to_dict(), indent=2)
    if args.output:
        with open(args.output, "w") as f:
            f.write(out + "\n")
    else:
        print(out)


if __name__ == "__main__":
    main()

