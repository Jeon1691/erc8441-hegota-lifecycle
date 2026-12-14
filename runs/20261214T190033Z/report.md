# Run 20261214T190033Z on chain 705632405

all checks: PASS

| step | actor | auth | type | gas used | tx |
|---|---|---|---|---:|---|
| register | recipient | secp256k1 (ECDSA) | eip1559 | 539,007 | [0xf1e5e83f](https://dora.hegota-devnet-0.ethpandaops.io/tx/0xf1e5e83fd7eb7db2739082961c6014d601d754759eeec00b70b45ed0c37c2c60) |
| pay-0 | sender | secp256k1 (ECDSA) | eip1559 | 204,600 | [0x6cf7921b](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x6cf7921b52778025430b21ec93ed7b5e87375b2854a00a566efabc5f7af9e277) |
| announce-0 | sender | secp256k1 (ECDSA) | eip1559 | 105,368 | [0x0c290e42](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x0c290e427cc0a46ad6ebeb472cd8edef490df8fdb9acd725b9b547f88fbffb8c) |
| pay-1 | sender | secp256k1 (ECDSA) | eip1559 | 204,600 | [0xb06e7b65](https://dora.hegota-devnet-0.ethpandaops.io/tx/0xb06e7b65aa3e8e9579955d484d09fb0efc7d005dcf1afb1861ea45dfbeb0fc0a) |
| announce-1 | sender | secp256k1 (ECDSA) | eip1559 | 105,368 | [0x4ab1f922](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x4ab1f922253b4f4db7ff18af0dff61a31f856f5f36764de4a7d9ec893ab2a7a7) |
| pay-2 | sender | secp256k1 (ECDSA) | eip1559 | 204,600 | [0x4fd97ffe](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x4fd97ffe421eb739db69500e26121aa793741952a1b2e1ef7c9cbb2f41e33796) |
| announce-2 | sender | secp256k1 (ECDSA) | eip1559 | 105,368 | [0x72feeacb](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x72feeacb81447a5963a4d44ecd784dd473393b117642d0f4924c4edd40ceee14) |
| migrate-0 | recipient (stealth address 0) | secp256k1 (ECDSA), EIP-7702 auth + SETSELFDELEGATE, the last ECDSA act of this address | 0x4 | 178,040 | [0x85d5f0fd](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x85d5f0fd03d8121f130fd08b22b2de6467d0e2326a63710a04f684f39953051f) |
| frame-0-0 | recipient (stealth address 0) | leanSPHINCS PROOF frame (0x81a3) | 0x6 | 385,184 | [0x0e1953de](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x0e1953de704d025c51ddae18ce9b8cd4d3d7ee96368d3140e941c07725a4d262) |
| sweep-0 | recipient (stealth address 0) | leanSPHINCS PROOF frame (0x81a3), balance to the recipient sink | 0x6 | 568,976 | [0xf8f6bd07](https://dora.hegota-devnet-0.ethpandaops.io/tx/0xf8f6bd078283af259f0e0602044e06b81b53d0bcc944fc4a873da8d33f4aff80) |
| migrate-1 | recipient (stealth address 1) | secp256k1 (ECDSA), EIP-7702 auth + SETSELFDELEGATE, the last ECDSA act of this address | 0x4 | 178,040 | [0xebf57c0b](https://dora.hegota-devnet-0.ethpandaops.io/tx/0xebf57c0bf48f1690b5a24dcc7bad2b65137acc3050f809622ee0cb0b7e7d6acc) |
| frame-1-0 | recipient (stealth address 1) | leanSPHINCS PROOF frame (0x81a3) | 0x6 | 385,184 | [0x133eccc1](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x133eccc1d9c4fd4f8db1da4862e936a73aa7e9cf11bcaa22f77d9ddfb3b2612b) |
| sweep-1 | recipient (stealth address 1) | leanSPHINCS PROOF frame (0x81a3), balance to the recipient sink | 0x6 | 568,976 | [0x7a551a12](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x7a551a123b7556f3c643126bdebfb980f1a11e7fb99f3721948f168c722d155b) |
| migrate-2 | recipient (stealth address 2) | secp256k1 (ECDSA), EIP-7702 auth + SETSELFDELEGATE, the last ECDSA act of this address | 0x4 | 178,040 | [0xcbc4e131](https://dora.hegota-devnet-0.ethpandaops.io/tx/0xcbc4e1314e2b431248ab7405561af9349248c669a3f31064a52a32338d361571) |
| frame-2-0 | recipient (stealth address 2) | leanSPHINCS PROOF frame (0x81a3) | 0x6 | 385,184 | [0x56f0c225](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x56f0c22512c941bdd31c2771fe9b7f9efa324889c570a6ca3a312d395b79861c) |
| sweep-2 | recipient (stealth address 2) | leanSPHINCS PROOF frame (0x81a3), balance to the recipient sink | 0x6 | 568,976 | [0x4a94ae0c](https://dora.hegota-devnet-0.ethpandaops.io/tx/0x4a94ae0c1497e3375a3de1caf3e83deb03fd712ad9bb398b2265ec146e10819e) |

| addr | stealth address | code = 0xef0101 \|\| template | slot0 = keccak(pk) from recipient seed | ECDSA tx after migration | swept to sink |
|---|---|---|---|---|---|
| 0 | 0xbcfFcD8Cfd3C38f7C39d189A5e66926366316502 | true | true | not included, nonce unchanged (RPC returned a hash, tx never pooled) | 0.193088129735110648 ETH |
| 1 | 0xbb20bE4C00277cBa8c30A957E36f8E7f5fecF8BE | true | true | not included, nonce unchanged (RPC returned a hash, tx never pooled) | 0.193088130987967668 ETH |
| 2 | 0xF174fAb890BA1b9E71E939C7dD8B3206A5aB5f03 | true | true | not included, nonce unchanged (RPC returned a hash, tx never pooled) | 0.193088129377228812 ETH |
