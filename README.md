# Uniswap v4 Hook Flag Decoder & Calldata Gas Calculator

Zero-dependency Python CLI to decode all **14 Uniswap v4 Hook permission bits** (`uint160(addr) & 0x3FFF`), flag return-delta custody permissions (`0x000F`), and compute EIP-2028 calldata gas savings from leading zero bytes.

- **Online browser version (no install + offline EIP-1014 CREATE2 Salt Verifier)**: [trxvanity.xyz/tools/uniswap-v4-hook-decoder](https://trxvanity.xyz/tools/uniswap-v4-hook-decoder)
- **Zero-trust NVIDIA L4 GPU CREATE2 Salt & HookMiner (~1.36 GH/s, 4,000x faster than Foundry CPU)**: [trxvanity.xyz/create2](https://trxvanity.xyz/create2) | [中文版 (trclh.vip/create2)](https://trclh.vip/create2)
- **Full GPU vs Foundry CPU Benchmark**: [EVM CREATE2 & Uniswap v4 HookMiner Benchmark](https://trxvanity.xyz/guides/create2-benchmark)

## Quick Start

```bash
python3 decoder.py 0x000000001234567890abcdef1234567890ab00c0
python3 decoder.py 0x000000001234567890abcdef1234567890ab00c0 --json
```

## Example Output

```text
Address       : 0x000000001234567890abcdef1234567890ab00c0
Hook Mask     : 0x00c0 (0b00000011000000) — 2 active flags
Return-Delta? : No
Leading 0s    : 8 hex chars (5 zero bytes, saves 60 calldata gas/tx)
Active Flags  :
  - [0x0080] BEFORE_SWAP: Swap pre-hook
  - [0x0040] AFTER_SWAP: Swap post-hook
```

## Run Tests

```bash
python3 -m unittest test_decoder.py
```

## Related Resources

- [Profanity2 & HookMiner Alternative: Zero-Trust CREATE2 Mining](https://trxvanity.xyz/guides/profanity2-create2-alternative)
- [Free 100% Client-Side EVM Vanity Address Generator](https://trxvanity.xyz/tools/evm-vanity-generator)

## License

MIT
