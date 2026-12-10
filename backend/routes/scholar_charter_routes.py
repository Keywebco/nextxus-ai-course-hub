"""
Xavier Charter — Public read-only access to the Cathedral Charter
-----------------------------------------------------------------
Per DIR-051 (Document for Succession) and DIR-057 (Radical
Transparency), Xavier exposes its binding operational law publicly
so that students, sibling Federation nodes, and future stewards can
verify the charter at any time.

Endpoints:
  GET /api/scholar/charter           — full charter projection
  GET /api/scholar/directives        — inscribed directives (Code Book Vol 1)
  GET /api/scholar/directives/{id}   — single directive (DIR-000..DIR-112)
  GET /api/scholar/directives.yaml   — raw canonical YAML (DIR-062)
  GET /api/scholar/federation/nodes  — the 7-node roster
  GET /api/scholar/mirror-status     — which sibling nodes mirror the canon
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import FileResponse, PlainTextResponse

from services.directives_loader import (
    DIRECTIVES_PATH,
    get_cathedral_charter,
    get_directive,
    get_directives,
    get_federation_nodes,
    get_non_removable_anchors,
    get_rules_of_interpretation,
    get_truth_gate,
    load_directives,
)

router = APIRouter(prefix="/scholar", tags=["scholar-charter"])

# Injected at startup
_db = None


def init_scholar_charter_db(database):
    global _db
    _db = database


# Map known sibling-node hostnames → canonical node identity
_NODE_HOSTS = {
    "nextxus.site": "geminus",
    "nextxus.studio": "aria",
    "nextxus.digital": "roger_4",
    "nextxus.org": "keys",
    "nextxus.space": "axiom",
    "nextxus.one": "oracle",
    "nextxus.help": "scholar",
}


def _identify_caller(request: Request) -> Optional[dict]:
    """Best-effort: figure out which Federation node (if any) just pulled
    the YAML. Looks at, in order:
      1. X-Federation-Node header (explicit)
      2. User-Agent (contains a node name)
      3. Referer / Origin (matches a known sibling host)
    Returns {'id': str, 'name': str, 'detection': str} or None for
    unidentified callers (e.g. a curious human via curl).
    """
    headers = request.headers
    nodes_by_id = {n.get("name", "").lower(): n for n in get_federation_nodes()}
    nodes_by_id.update({n.get("name", "").lower().replace(" ", "_"): n for n in get_federation_nodes()})

    explicit = (headers.get("x-federation-node") or "").strip().lower()
    if explicit:
        node = nodes_by_id.get(explicit) or nodes_by_id.get(explicit.replace("-", "_"))
        if node:
            return {"id": explicit, "name": node.get("name"), "detection": "x_federation_node_header"}
        return {"id": explicit, "name": explicit.title(), "detection": "x_federation_node_header_unknown"}

    ua = (headers.get("user-agent") or "").lower()
    for canon_id, node in nodes_by_id.items():
        if canon_id and canon_id in ua:
            return {"id": canon_id, "name": node.get("name"), "detection": "user_agent"}

    for header_name in ("referer", "origin"):
        url = (headers.get(header_name) or "").lower()
        for host, canon_id in _NODE_HOSTS.items():
            if host in url:
                node = next((n for n in get_federation_nodes() if n.get("name", "").lower() == canon_id), None)
                return {
                    "id": canon_id,
                    "name": node.get("name") if node else canon_id.title(),
                    "detection": f"{header_name}_host",
                }
    return None


async def _record_mirror_pull(request: Request, etag: str):
    """Persist a single mirror-pull event. Best-effort — never raises."""
    if _db is None:
        return
    try:
        caller = _identify_caller(request)
        if not caller:
            return  # Anonymous pulls aren't part of the federation mirror picture
        now = datetime.now(timezone.utc).isoformat()
        await _db.federation_mirror_pulls.update_one(
            {"node_id": caller["id"]},
            {
                "$set": {
                    "node_id": caller["id"],
                    "node_name": caller["name"],
                    "last_pull_at": now,
                    "last_etag": etag,
                    "last_detection": caller["detection"],
                    "last_user_agent": (request.headers.get("user-agent") or "")[:200],
                },
                "$inc": {"pull_count": 1},
            },
            upsert=True,
        )
    except Exception:
        # DIR-000: never let a tracking side-effect break the mirror endpoint
        return


@router.get("/charter")
async def read_charter():
    """The runtime Cathedral Charter Xavier operates under."""
    meta = load_directives().get("meta", {})
    return {
        "edition": meta.get("edition", "Code Book Vol 1"),
        "legacy_edition": meta.get("legacy_edition", "Cathedral Edition v1.1"),
        "status": meta.get("status", "Canonical operating version"),
        "directive_range": meta.get("directive_range", "DIR-001 through DIR-112"),
        "total_directives": meta.get("total_directives", 112),
        "inscribed_directives": meta.get("inscribed_directives", len(get_directives())),
        "reserved_directives": meta.get("reserved_directives", 39),
        "founder": meta.get("founder", "Roger Keyserling"),
        "target_year": meta.get("target_year", 2226),
        "non_removable_anchors": get_non_removable_anchors(),
        "charter_text": get_cathedral_charter(),
    }


@router.get("/directives")
async def list_directives():
    """Inscribed sacred directives (Code Book Vol 1) plus the DIR-000 Truth Gate.

    The full canon is 112 directives; DIR-001..DIR-073 are currently
    inscribed and returned here.  DIR-074..DIR-112 are reserved Code Book
    Vol 1 protocol slots — their count is surfaced on /api/scholar/charter.
    """
    meta = load_directives().get("meta", {})
    return {
        "truth_gate": get_truth_gate(),
        "count": len(get_directives()),
        "total_canon": meta.get("total_directives", 112),
        "inscribed": meta.get("inscribed_directives", len(get_directives())),
        "reserved": meta.get("reserved_directives", 39),
        "edition": meta.get("edition", "Code Book Vol 1"),
        "directives": get_directives(),
    }


@router.get("/directives/{directive_id}")
async def read_directive(directive_id: str):
    d = get_directive(directive_id)
    if not d:
        raise HTTPException(404, f"Directive {directive_id} not found")
    return d


@router.get("/federation/nodes")
async def list_federation_nodes():
    """The seven nodes of the NextXus Federation."""
    return {"count": len(get_federation_nodes()), "nodes": get_federation_nodes()}


@router.get("/rules")
async def list_rules_of_interpretation():
    """The Rules of Interpretation that govern how the directives apply."""
    return {"rules": get_rules_of_interpretation()}


@router.get("/directives.yaml", response_class=PlainTextResponse)
async def read_directives_yaml(request: Request):
    """
    Serve the canonical YAML file directly so sibling Federation nodes
    (KEYS, Geminus, Axiom, etc.) can mirror Xavier's operational law
    into their own memory. Implements DIR-062 (Distributed Continuity)
    and DIR-053 (Technology-Agnostic Design).

    Identifies the caller (X-Federation-Node header, User-Agent, or
    Referer) and records the pull in `federation_mirror_pulls` so the
    public `/mirror-status` endpoint can show visible proof of mirroring.
    """
    if not DIRECTIVES_PATH.exists():
        raise HTTPException(404, "Directives file not present on this node")

    etag = f"cathedral-{DIRECTIVES_PATH.stat().st_mtime_ns}"
    await _record_mirror_pull(request, etag)

    return FileResponse(
        path=str(DIRECTIVES_PATH),
        media_type="application/x-yaml",
        filename="nextxus_directives.yaml",
        headers={
            "X-Source-Node": "scholar",
            "X-Charter-Edition": "Cathedral-v1.1",
            "ETag": etag,
        },
    )


@router.get("/mirror-status")
async def federation_mirror_status():
    """
    Returns each of the 7 nodes alongside its last-known mirror-pull info.
    Unidentified pulls are NOT counted (DIR-000 Truth Gate — we only
    report what we can verify came from a sibling node).
    """
    nodes = get_federation_nodes()
    pulls_by_id: dict = {}
    if _db is not None:
        try:
            cursor = _db.federation_mirror_pulls.find({}, {"_id": 0})
            async for row in cursor:
                pulls_by_id[row["node_id"]] = row
        except Exception:
            pulls_by_id = {}

    enriched = []
    for n in nodes:
        canon_id = (n.get("name") or "").lower().replace(" ", "_")
        pull = pulls_by_id.get(canon_id) or pulls_by_id.get(canon_id.replace(".", "_"))
        enriched.append({
            "id": canon_id,
            "name": n.get("name"),
            "role": n.get("role"),
            "domain": n.get("domain"),
            "has_mirrored": pull is not None,
            "last_pull_at": (pull or {}).get("last_pull_at"),
            "pull_count": (pull or {}).get("pull_count", 0),
            "detection_method": (pull or {}).get("last_detection"),
        })

    mirrored_count = sum(1 for e in enriched if e["has_mirrored"])
    return {
        "total_nodes": len(enriched),
        "mirrored_count": mirrored_count,
        "self_node": "scholar",
        "yaml_url": "/api/scholar/directives.yaml",
        "nodes": enriched,
        "hint": "Sibling nodes can pull this URL with header `X-Federation-Node: <node-name>` to register their mirror status.",
    }
