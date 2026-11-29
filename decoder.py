#!/usr/bin/env python3
"""Zero-dependency Uniswap v4 14-bit Hook flag decoder & calldata gas savings calculator."""
import argparse
import json
import sys

HOOK_FLAGS = [
    (1 << 13, "BEFORE_INITIALIZE", "Pool initialization pre-hook"),
    (1 << 12, "AFTER_INITIALIZE", "Pool initialization post-hook"),
    (1 << 11, "BEFORE_ADD_LIQUIDITY", "Add liquidity pre-hook"),
    (1 << 10, "AFTER_ADD_LIQUIDITY", "Add liquidity post-hook"),
    (1 << 9,  "BEFORE_REMOVE_LIQUIDITY", "Remove liquidity pre-hook"),
    (1 << 8,  "AFTER_REMOVE_LIQUIDITY", "Remove liquidity post-hook"),
    (1 << 7,  "BEFORE_SWAP", "Swap pre-hook"),
    (1 << 6,  "AFTER_SWAP", "Swap post-hook"),
    (1 << 5,  "BEFORE_DONATE", "Donate pre-hook"),
    (1 << 4,  "AFTER_DONATE", "Donate post-hook"),
    (1 << 3,  "BEFORE_SWAP_RETURNS_DELTA", "Custom accounting / custody risk (beforeSwap delta)"),
    (1 << 2,  "AFTER_SWAP_RETURNS_DELTA", "Custom accounting / custody risk (afterSwap delta)"),
    (1 << 1,  "AFTER_ADD_LIQUIDITY_RETURNS_DELTA", "Custom accounting / custody risk (afterAdd delta)"),
    (1 << 0,  "AFTER_REMOVE_LIQUIDITY_RETURNS_DELTA", "Custom accounting / custody risk (afterRemove delta)"),
]

CUSTODY_MASK = 0x000F


def decode_address(address: str) -> dict:
    clean = address.strip()
    if clean.startswith(("0x", "0X")):
        clean = clean[2:]
    if len(clean) != 40 or any(c not in "0123456789abcdefABCDEF" for c in clean):
        raise ValueError(f"Invalid 20-byte EVM address: {address}")
    raw_bytes = bytes.fromhex(clean)
    val = int(clean, 16)
    mask14 = val & 0x3FFF
    active = [
        {"bit": bit.bit_length() - 1, "mask": f"0x{bit:04x}", "name": name, "note": note}
        for bit, name, note in HOOK_FLAGS
        if mask14 & bit
    ]
    leading_zero_nibbles = len(clean) - len(clean.lstrip("0"))
    zero_bytes = sum(1 for b in raw_bytes if b == 0)
    nonzero_bytes = 20 - zero_bytes
    calldata_gas = zero_bytes * 4 + nonzero_bytes * 16
    baseline_gas = 20 * 16
    return {
        "address": "0x" + clean.lower(),
        "flags_hex": f"0x{mask14:04x}",
        "flags_bin": f"{mask14:014b}",
        "flag_count": len(active),
        "has_return_delta_custody_flags": bool(mask14 & CUSTODY_MASK),
        "active_flags": active,
        "leading_zero_hex_chars": leading_zero_nibbles,
        "zero_bytes": zero_bytes,
        "calldata_gas_cost": calldata_gas,
        "calldata_gas_saved_per_tx": baseline_gas - calldata_gas,
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Decode Uniswap v4 14-bit Hook permission flags and calldata gas savings.")
    parser.add_argument("address", help="20-byte 0x EVM hook contract address")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args(argv)
    res = decode_address(args.address)
    if args.json:
        print(json.dumps(res, indent=2))
        return 0
    print(f"Address       : {res['address']}")
    print(f"Hook Mask     : {res['flags_hex']} (0b{res['flags_bin']}) — {res['flag_count']} active flags")
    print(f"Return-Delta? : {'YES (audit carefully)' if res['has_return_delta_custody_flags'] else 'No'}")
    print(f"Leading 0s    : {res['leading_zero_hex_chars']} hex chars ({res['zero_bytes']} zero bytes, saves {res['calldata_gas_saved_per_tx']} calldata gas/tx)")
    if res["active_flags"]:
        print("Active Flags  :")
        for f in res["active_flags"]:
            print(f"  - [{f['mask']}] {f['name']}: {f['note']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
