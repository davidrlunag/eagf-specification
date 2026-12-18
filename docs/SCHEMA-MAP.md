# SCHEMA-MAP — trazabilidad entre requisitos y artefactos

Cada campo de estos esquemas existe para satisfacer un requisito de
`draft-luna-eagf-agent-delegation-semantics-05` o una regla de conformidad del
corpus EAGF. Esta tabla es la prueba de que el esquema no es decorativo: si un
campo no aparece aquí, sobra.

## 1. Qué cambió y por qué

| Antes | Ahora | Motivo |
|---|---|---|
| `trust-claim.json` con `score: 0-100`, `verdict: TRUSTED/DENIED`, dimensiones 0-25 | **`reliance-claim.json`** con `question`, `justified`, `basis[]`, `not_established[]` | El draft declara en §1.2 que **no** define un score universal de confianza. Un producto que emite uno contradice los requisitos que propone. |
| `evidence.json` con `source: REGISTRY/AUDIT_LOG/...` | `kind: self_report \| platform_record \| third_party_record`, más `verification`, `attestation` y `anchoring` separados | REQ-5: la procedencia es un eje; verificar el registro y atestiguar la afirmación son otros dos. Antes el distinguidor central de `EVD-004` **no se podía expresar**. |
| `agent_aai` con `pattern: ^alygin://` | `agent_id` con `spiffe://` / `did:` / `urn:` / `https://`, y `aliases[]` para el esquema heredado | Un esquema de URI propietario como raíz de identidad es el lock-in que un estándar debe evitar. |
| `authority: ["read_invoices", "approve_payment"]` | `authority_grants: [bounded_authority_scope]` | Una lista de nombres de acción es **permiso de infraestructura**, no Autoridad organizacional (RM-003C). REQ-1 exige propósito, límites y delegador. |
| `decision.json` con `agent_aai` como quien decide y `outcome: APPROVED` | **`recommendation.json`** + **`decision.json`** separados, con `adoption_rule` y `adopted_by` obligatorios | HV-08/HV-18: la salida de un agente **no es** una Decisión sin una regla de adopción. El esquema anterior cometía exactamente el colapso que el framework prohíbe. |
| `confidence: integer 0-100` | `qualified_confidence: {value, scale, method}` | `ASM-002` exige escala e interpretación identificables; `ASM-003` prohíbe leer una Confianza como probabilidad sin método. |
| `audit_trail.trust_score_at_time: 0-100` | eliminado | No hay score que registrar. |

## 2. Reglas de conformidad que ahora son estructurales

Estas no son recomendaciones en prosa: el validador las rechaza.

| Regla | Dónde vive | Qué la hace cumplir |
|---|---|---|
| `EVD-004` / HV-20 — el autoinforme no prueba la acción | `reliance-claim.json` | `justified: JUSTIFIED` exige al menos un `evidence_kind` distinto de `self_report` (`contains` + `not`) |
| REQ-4 — el Outcome no se supone verificado por un booleano | `reliance-claim.json` | `justified: JUSTIFIED` exige `outcome_basis` con al menos una evidencia no `self_report`; el assessment exige que el evaluador nombre las evidencias del Outcome |
| `attested` no es un estado de verificación | `common.json`, `evidence.json` | `verification.state` no incluye `attested`; `attestation` es un miembro separado con `by` y `method` |
| Todo estado de verificación distinto de `not_checked` exige parte y método | `evidence.json` | `allOf[0]`: `verification` debe llevar `by` y `method` |
| La verificación almacenada es rebatible | `eagf/checker.py` | recomputa el digest del contenido y puede reportar `failed` donde el estado guardado decía `recomputed` |
| Lo no establecido debe declararse | `reliance-claim.json` | `justified: JUSTIFIED` exige `not_established: []`; con algo pendiente, el veredicto honesto es `CONDITIONAL` |
| HV-18 — sin regla de adopción no hay Decisión | `decision.json` | `adoption_rule` en `required` |
| REQ-2 — tres hechos distintos | `decision.json` | `account`, `presented_to_approver`, `adopted_by` los tres en `required`, con descripción de que no se infieren entre sí |
| HV-08 — Recomendación ≠ Decisión | `recommendation.json` | `additionalProperties: false` y **ausencia** de campos de adopción: no hay dónde registrar `adopted_by` |
| REQ-1 — límites obligatorios | `common.json#bounded_authority_scope` | `excludes` en `required` con `minItems: 1` |
| REQ-1 — mandato no agotable por acumulación | `common.json#cumulative_bound` | campo presente y tipado; obligatorio por perfil, no por esquema base |
| RM-007 — agente revocado o retirado no conserva Autoridad | `agent-profile.json` | `if lifecycle_state in {revoked, retired} then authority_grants.maxItems: 0`; otherwise `minItems: 1` |
| REQ-6 — dueño responsable identificable | `agent-profile.json` | `accountable_owner` en `required`, con `kind` y `resolvable_at` |
| REQ-2 — status en el momento de uso | `common.json#revocation_status` | exige `checked_at`; `unknown` es un valor explícito |
| REQ-8 — integridad histórica | `common.json#integrity` | `record_digest` + `prev_digest` + `log_receipt` y `anchoring` opcionales |
| Interoperabilidad de identificador | `common.json#agent_id` | `pattern` que rechaza esquemas privados |

## 3. Mapa de esquemas → requisitos

| Esquema | Requisitos que cubre | No cubre |
|---|---|---|
| `common.json` | definiciones compartidas | — |
| `agent-profile.json` | REQ-1 (parcial), REQ-6, REQ-3 (vía `purpose.exclusions`) | REQ-2, REQ-4 |
| `evidence.json` | REQ-5, REQ-8 (vía `integrity`), REQ-3 (`handling`) | REQ-1 |
| `recommendation.json` | REQ-3 (`context_qualification`), HV-08/HV-18 | REQ-2 (por diseño) |
| `decision.json` | REQ-2, REQ-6, REQ-3 | REQ-4 |
| `reliance-claim.json` | REQ-5, REQ-7, HV-20, HV-06, HV-07 | REQ-4 |

**Falta `action.json`.** REQ-2 (la acción referencia la Decisión) y REQ-4 (la
Acción no se colapsa con el Outcome) no se pueden demostrar sin un registro de
acción. Es el siguiente ladrillo, deliberadamente fuera de este incremento.

## 4. Cómo se ejecuta

Sin dependencias — funciona en un intérprete pelado, sin red:

```bash
cd eagf-specification
python -m eagf.validate_cli --selftest   # 45 comprobaciones + 18 ejemplos + 17 fixtures
python -m eagf.validate_cli --examples
python -m eagf.validate_cli examples/carrier-pickup-basis-unknown/01-evidence-e1-delivery-confirmation.json
```

El selftest valida también los registros de `examples/` contra el schema
inferido y comprueba que todos los `$ref` de la familia de schemas resuelvan.

Con `jsonschema` instalado, el mismo comando usa la implementación completa de
draft 2020-12 (incluida validación de `format`) sin cambiar nada.

El backend se imprime en cada ejecución: `backend: mini` o
`backend: jsonschema`.

## 5. Por qué el validador no depende de nada

Porque un artefacto de conformidad que necesita instalar algo para correr es un
documento, no una prueba. `minischema.py` implementa exactamente los keywords
que estos esquemas usan; si un esquema introduce uno no soportado, **falla con
error** en lugar de validar de menos. Esa elección importa: un validador que
ignora en silencio lo que no entiende produce confianza falsa, que es el fallo
que este proyecto entero intenta evitar.

---

**Schema change (2026-11-27): two axes.** `kind` is provenance only
(`self_report`, `platform_record`, `third_party_record`). What an independent
party has done with a record is carried separately in `verification`.

**Schema change (2026-12-16): verification is about the record.** `attested` was
removed from the verification enum and moved to `attestation`, with `by` and
`method`. `unresolvable` is a verification state; every state other than
`not_checked` requires `by` and `method`. A self-report may carry a verification
state: recomputing a record and attesting to its assertion are different acts,
and a recomputed self-report is still not independent proof of the assertion.
Anchoring became an explicit member of `integrity`.

The single-axis enum this replaces had a value called `externally_verifiable`
that required an attestor, so a record produced by an independent observer,
attested by nobody and recomputed by nobody had no representation.
