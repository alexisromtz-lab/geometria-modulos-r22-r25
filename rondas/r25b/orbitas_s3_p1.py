#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Orbitas del grupo anharmonico S3 sobre P^1(F_p).

Generadores: t -> 1-t, t -> 1/t (S3 = stabilizer del marco {0,1,inf}).
Articulo de lectura: la particion 3/3 de P^1(F5) usada en R25b es
{0,1,inf} (especial) vs {2,3,4} (que en realidad es la orbita armonica
{-1,2,1/2}={4,2,3}, estabilizador C2; no hay orbita equianharmonica
porque -3=2 no es cuadrado mod 5).
"""
from __future__ import annotations


def s3_orbits(p: int) -> list[list[int]]:
    """Orbitas de S3 sobre P^1(F_p); -1 representa infinito."""
    pts: list[int] = list(range(p)) + [-1]

    def neg(t: int) -> int:
        return -1 if t == -1 else (-t) % p

    def inv(t: int) -> int:
        if t == -1:
            return 0
        if t == 0:
            return -1
        return pow(t, -1, p)

    def one_minus(t: int) -> int:
        return -1 if t == -1 else (1 - t) % p

    seen: set[int] = set()
    out: list[list[int]] = []
    for t0 in pts:
        if t0 in seen:
            continue
        orb: set[int] = set()
        stack = [t0]
        while stack:
            u = stack.pop()
            if u in orb:
                continue
            orb.add(u)
            stack.append(one_minus(u))
            stack.append(inv(u))
        seen |= orb
        out.append(sorted(orb, key=lambda x: (x == -1, x)))
    out.sort(key=lambda o: (-len(o), o))
    return out


def tipo(p: int, orb: list[int]) -> str:
    s = set(orb)
    if s == {-1, 0, 1}:
        return "especial {0,1,inf}"
    if s == {(p - 1) % p, 2, pow(2, -1, p)}:
        return "armonica {-1,2,1/2} (C2)"
    if len(orb) == 2:
        return "equianharmonica (C3)"
    return f"generica (tam {len(orb)})"


def main() -> None:
    for p in (5, 7, 11, 13):
        os_ = s3_orbits(p)
        print(f"p={p}  |P^1(F_{p})|={p + 1}")
        for o in os_:
            print(f"  tam {len(o)}: {[(-1 if x == -1 else x) for x in o]}  {tipo(p, o)}")
        if p == 5:
            esp = [x for x in os_ if set(x) == {-1, 0, 1}]
            arm = [x for x in os_ if set(x) == {(p - 1) % p, 2, pow(2, -1, p)}]
            assert len(esp) == 1 and len(arm) == 1
            print("  match R25b: especial=3 lineas (96/64), armonica=3 lineas (144/72)")
        print()


if __name__ == "__main__":
    main()
