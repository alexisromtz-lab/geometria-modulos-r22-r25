#!/usr/bin/env python3.12
# -*- coding: utf-8 -*-
"""Deposita/verifica la nueva versión v1.1.0 de geometria-modulos-r22-r25 en Zenodo.

Modos:
  python3.12 depositar_zenodo.py                         # ensayo, sin red
  ZENODO_TOKEN=... python3.12 depositar_zenodo.py --ejecutar
  ZENODO_TOKEN=... python3.12 depositar_zenodo.py --ejecutar --nueva-version 25541118

Por defecto crea una nueva versión del registro publicado 25541118 (v1.0.0),
bajo el mismo concepto 10.5281/zenodo.25541117. Reanuda un borrador existente
del concepto si hay exactamente uno; si hay varios, falla cerrado.

Seguridad:
1. Ensayo por defecto: valida manifiestos y muestra el plan sin red.
2. Sólo envía si --ejecutar y ZENODO_TOKEN está en el entorno.
3. Nunca imprime el token.
4. Fail-closed si falta archivo, el manifiesto no cuadra, el metadata no tiene
   versión/licencia/ORCID esperados o aparecen DOI/placeholders pendientes.
5. El recibo sólo se escribe tras confirmar published/submitted=True.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

AQUI = Path(__file__).resolve().parent
TAR_NOMBRE = "geometria-modulos-r22-r25-v1.1.0.tar.gz"
ARCHIVO = next(
    (p for p in (AQUI / TAR_NOMBRE, AQUI.parent / TAR_NOMBRE) if p.exists()),
    AQUI / TAR_NOMBRE,
)
META = AQUI / ".zenodo.json"
MANIFIESTO = AQUI / "MANIFEST.sha256"
RECIBO = ARCHIVO.parent / "receipt_zenodo_v1.1.0.json"
ORCID = "0009-0001-9116-075X"
LICENCIA = "cc-by-4.0"
VERSION = "1.1.0"
CONCEPTO = "10.5281/zenodo.25541117"
PARENT_ID_DEFECTO = 25541118
BASE = "https://zenodo.org/api"


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def leer_meta() -> dict:
    try:
        doc = json.loads(META.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"FAIL-CLOSED: .zenodo.json inválido: {exc}")
    if doc.get("license") != LICENCIA:
        raise SystemExit("FAIL-CLOSED: licencia inesperada en .zenodo.json")
    if doc.get("version") != VERSION:
        raise SystemExit(f"FAIL-CLOSED: version inesperada en .zenodo.json: {doc.get('version')}")
    if not doc.get("publication_date"):
        raise SystemExit("FAIL-CLOSED: falta publication_date en .zenodo.json")
    creators = doc.get("creators") or []
    if not any(c.get("orcid") == ORCID for c in creators):
        raise SystemExit("FAIL-CLOSED: falta ORCID en creators")
    for c in creators:
        if str(c.get("orcid") or "").startswith(("http://", "https://")):
            raise SystemExit("FAIL-CLOSED: ORCID en .zenodo.json no debe llevar prefijo HTTP")
    texto = json.dumps(doc, ensure_ascii=False).lower()
    if "pendiente de depósito" in texto or "pendiente de deposito" in texto or "[doi" in texto:
        raise SystemExit("FAIL-CLOSED: metadata con DOI pendiente/placeholder")
    if CONCEPTO not in str(doc.get("notes") or ""):
        raise SystemExit("FAIL-CLOSED: notes sin DOI de concepto")
    rels = doc.get("related_identifiers") or []
    if not any(str(r.get("identifier")) == "10.5281/zenodo.25541118" for r in rels):
        raise SystemExit("FAIL-CLOSED: falta relación con la versión v1.0.0 (25541118)")
    return doc


def validar() -> dict:
    if not MANIFIESTO.exists():
        raise SystemExit("FAIL-CLOSED: falta MANIFEST.sha256")
    lineas = [l for l in MANIFIESTO.read_text(encoding="utf-8").splitlines() if l.strip()]
    if len(lineas) < 30:
        raise SystemExit(f"FAIL-CLOSED: manifiesto demasiado corto ({len(lineas)})")
    p = subprocess.run(["shasum", "-a", "256", "-c", "MANIFEST.sha256"],
                       cwd=AQUI, text=True, capture_output=True)
    if p.returncode != 0:
        raise SystemExit("FAIL-CLOSED: MANIFEST.sha256 no verifica:\n" + p.stdout + p.stderr)
    if not ARCHIVO.exists():
        raise SystemExit(f"FAIL-CLOSED: falta {ARCHIVO.name}; corre primero el empaquetado")
    return {
        "archivo": ARCHIVO.name,
        "bytes": ARCHIVO.stat().st_size,
        "sha256": sha256(ARCHIVO),
        "manifiesto_entradas": len(lineas),
        "meta": leer_meta(),
    }


def publicar(meta: dict, ctx: dict, parent_id: int | None) -> dict:
    token = os.environ.get("ZENODO_TOKEN", "")
    if not token:
        raise SystemExit("NO_MEDIDO: --ejecutar exige ZENODO_TOKEN en el entorno")
    cab = {"Authorization": f"Bearer {token}", "Content-Type": "application/json",
           "Accept": "application/json"}

    def peticion(url: str, datos: bytes | None = None, metodo: str = "POST",
                 tipo: str = "application/json") -> dict:
        headers = dict(cab)
        headers["Content-Type"] = tipo
        req = Request(url, data=datos, headers=headers, method=metodo)
        with urlopen(req, timeout=120) as r:
            cuerpo = r.read().decode("utf-8")
        return json.loads(cuerpo) if cuerpo.strip() else {}

    def borrador_existente() -> tuple[int, dict] | None:
        parent = peticion(f"{BASE}/deposit/depositions/{parent_id}", metodo="GET")
        concept = str(parent.get("conceptrecid") or "")
        if not concept:
            raise SystemExit("FAIL-CLOSED: registro padre sin conceptrecid")
        if concept != "25541117":
            raise SystemExit(f"FAIL-CLOSED: conceptrecid inesperado: {concept}")
        try:
            deps = peticion(
                f"{BASE}/deposit/depositions?q={quote('conceptrecid:' + concept)}&size=50&sort=mostrecent",
                metodo="GET",
            )
        except Exception:
            deps = peticion(f"{BASE}/deposit/depositions?size=100&sort=mostrecent", metodo="GET")
        if isinstance(deps, dict):
            if isinstance(deps.get("hits"), dict):
                deps = deps["hits"].get("hits") or []
            elif isinstance(deps.get("depositions"), list):
                deps = deps["depositions"]
            else:
                deps = []
        borradores = []
        for d in deps or []:
            if str(d.get("conceptrecid") or "") != concept:
                continue
            if d.get("submitted") is False or d.get("state") in ("unsubmitted", "inprogress", "draft"):
                borradores.append(d)
        if len(borradores) > 1:
            ids = ", ".join(str(d.get("id")) for d in borradores)
            raise SystemExit(
                f"FAIL-CLOSED: hay {len(borradores)} borradores del concepto {concept}: {ids}; "
                "elimina los sobrantes en Zenodo antes de reintentar"
            )
        if not borradores:
            return None
        did = int(borradores[0]["id"])
        draft = peticion(f"{BASE}/deposit/depositions/{did}", metodo="GET")
        return did, draft

    if parent_id is not None:
        # Validar el token antes de crear/reanudar nada.
        peticion(f"{BASE}/deposit/depositions?size=1", metodo="GET")
        reanudado = borrador_existente()
        if reanudado is not None:
            did, draft = reanudado
            modo = "nueva-version-reanudada"
        else:
            resp = peticion(f"{BASE}/deposit/depositions/{parent_id}/actions/newversion", b"{}")
            latest = (resp.get("links") or {}).get("latest_draft")
            draft = peticion(latest, metodo="GET") if latest else resp
            did = draft.get("id") or resp.get("id")
            if not did:
                raise SystemExit("FAIL-CLOSED: newversion sin id de borrador")
            modo = "nueva-version"
        for f in draft.get("files") or []:
            if f.get("id") is not None:
                try:
                    peticion(f"{BASE}/deposit/depositions/{did}/files/{f['id']}", metodo="DELETE")
                except Exception:
                    pass
        links = draft.get("links") or {}
        bucket = links.get("bucket")
        if not bucket:
            raise SystemExit("FAIL-CLOSED: borrador sin links.bucket")
        with ARCHIVO.open("rb") as fh:
            peticion(f"{bucket.rstrip('/')}/{ARCHIVO.name}", fh.read(),
                     metodo="PUT", tipo="application/octet-stream")
        peticion(f"{BASE}/deposit/depositions/{did}",
                 json.dumps({"metadata": meta}).encode("utf-8"), metodo="PUT")
        pub = peticion(f"{BASE}/deposit/depositions/{did}/actions/publish", b"{}")
        final = peticion(f"{BASE}/deposit/depositions/{did}", metodo="GET")
        if final.get("submitted") is not True or final.get("state") != "done":
            raise SystemExit(
                "FAIL-CLOSED: publish no confirmó submitted=True y state=done; "
                "no se escribe recibo"
            )
        doi = final.get("doi") or pub.get("doi") or draft.get("doi")
        if not str(doi or "").startswith("10.5281/zenodo."):
            raise SystemExit("FAIL-CLOSED: publish sin DOI válido")
        rec = {
            "id": did,
            "doi": doi,
            "conceptdoi": final.get("conceptdoi") or "10.5281/zenodo.25541117",
            "modo": modo,
            "estado": "published",
            "submitted": True,
            "state": "done",
            "sha256": ctx["sha256"],
            "archivo": ctx["archivo"],
        }
        RECIBO.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
        return rec
    raise SystemExit("FAIL-CLOSED: usar --nueva-version <parent_id>; no crear concepto nuevo")


def main() -> int:
    args = sys.argv[1:]
    ejecutar = "--ejecutar" in args
    parent_id = PARENT_ID_DEFECTO
    if "--nueva-version" in args:
        parent_id = int(args[args.index("--nueva-version") + 1])
    ctx = validar()
    if not ejecutar:
        print(json.dumps({
            "modo": "ensayo",
            "archivo": ctx["archivo"],
            "bytes": ctx["bytes"],
            "sha256": ctx["sha256"],
            "manifiesto_entradas": ctx["manifiesto_entradas"],
            "title": ctx["meta"].get("title"),
            "orcid": ORCID,
            "licencia_registro": LICENCIA,
            "nueva_version_de": parent_id,
            "concepto": CONCEPTO,
            "nota": "Sin red. Para depositar: ZENODO_TOKEN=... python3.12 depositar_zenodo.py --ejecutar",
        }, ensure_ascii=False, indent=2))
        return 0
    print(json.dumps(publicar(ctx["meta"], ctx, parent_id), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
