# Publicar la `-05`

El fichero que se publica es este:

```
docs/delegation/draft-luna-eagf-agent-delegation-semantics-05.md
```

Es fuente **kramdown-rfc**. No se envía al datatracker directamente: se convierte
en `.txt` con Author Tools y **ese** `.txt` es lo que se sube.

---

## 1. Convertir

1. Abre <https://author-tools.ietf.org/>
2. Pega el contenido del `.md` (o súbelo). Formato de entrada: **kramdown-rfc**.
3. **Render**.

Obtendrás `.txt`, `.html` y un informe de `idnits`.

Si falla, lo más probable es una de estas tres cosas:

| Síntoma | Causa | Arreglo |
|---|---|---|
| Error en las referencias `EAGF-SPEC` / `EAGF-IMPL` / `DOYLE-SPARE-2026` / `HAIWC-2026` | Están declaradas a mano en el front matter | Es el único bloque manual; ajusta la indentación de las líneas |
| Referencia `I-D.*` no encontrada | Author Tools no pudo resolverla en el datatracker | Añade la entrada completa bajo `informative:` |
| Aviso sobre `area` | Es opcional en un envío individual | Bórralo |

---

## 2. Revisar a mano — tres cosas que ninguna herramienta comprueba

1. **REQ-8 apunta a «Status at Time of Use»**, no a un número de sección. Debe
   aparecer como referencia cruzada resuelta, no como «Section 8».
2. **Los identificadores `ECA-CONF-*` del Apéndice A existen** en WO-013. No
   inventes un identificador; si una fila no cubre la cláusula, quítala y anótalo.
3. **La fecha del documento coincide con el día del envío.** Ahora dice
   `2026-12-16`, y el front matter declara `submissiontype: independent`
   (sin esto el validador avisa de que falta el stream).

---

## 3. Enviar

<https://datatracker.ietf.org/submit/>

| Campo | Valor |
|---|---|
| Document name | `draft-luna-eagf-agent-delegation-semantics` |
| Revision | `05` |
| Format | el `.txt` renderizado |
| Intended status | **Informational** |
| Working group | **ninguno** — déjalo vacío |
| Authors | David Luna, `davidrlunag@gmail.com` |

Si marcas un WG por error, el borrador entra en el flujo de ese grupo en lugar
del de envío individual. Sin WG.

---

## 4. Después

- El anuncio en `i-d-announce` es automático. No hay que mandar nada.
- La `-04` deja de ser la revisión activa; el datatracker muestra la `-05`.
- Avisar a Tom Sato para que `[EAGF]` pase de `-04` a `-05`; a Chris D'Aloisio y
  Chris Davenport por la comparación con HAIWC; a la lista WIMSE por la respuesta
  de AIMS §11; y a Maureen Doyle-Spare si la cita entra en Related Work.
- El fixture de carrier pickup sigue congelado en `ffa42d8`; la comparación con
  HAIWC se mantiene sobre ese commit.

---

## Verificación hecha antes de entregarte esto

```
1035 lineas
31 anclas, sin duplicados
15 referencias cruzadas internas, todas resuelven
2 referencias directas RFC (RFC2119, RFC8174)
26 borradores del IETF citados = 26 declarados en el front matter
front matter: docname, title, category, submissiontype, ipr, date, author,
              normative, informative  -> todos presentes
```

Y el paquete de conformidad que cita está actualizado y corre:

```
python -m eagf.validate_cli --selftest
39 check(s), 0 failed   |   18 ejemplos   |   schema hygiene 0
```

## Lo que cambió desde la `-04`

- REQ-1: reglas de cumulative bound (Attempts, derivación por verificador,
  reemisión automática, subagentes), status at dispatch, retirada del
  accountable role, totales entre dominios.
- REQ-2: la binding alcanza el material consumido; perfil de adopción humana;
  firma del decisor sobre la petición o `action_digest` para acciones
  consecuentes.
- REQ-4: Outcome confirmado es distinto de la entrega del resultado; ausencia de
  entrega no es fallo ni permiso de retry; evidencia ligada a la operación;
  timeout antes de dispatch no es «not dispatched».
- REQ-5: evidence kind es solo procedencia; el estado de verificación es un eje
  sobre el registro; `attested` sale de la enum y pasa a `attestation`; un
  self-report puede llevar estado de verificación; estado almacenado deferable;
  anchoring explícito.
- Terminology: Attempt, Originating Grant, Accountable Role, Verification State,
  Attestation, Anchoring.
- Implementation Experience: el corpus independiente, la corrección de la
  lectura de -04 sobre self-report + attestation, y el vector de defeasibility.
- Related Work: AIMS §11, Sato, Wright, Janbjer, Doyle-Spare y HAIWC.
- Corrección del boilerplate BCP 14 para que las dos citas se rendericen.
