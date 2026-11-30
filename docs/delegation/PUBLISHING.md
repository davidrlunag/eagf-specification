# Publicar la `-04`

El fichero que se publica es este:

```
docs/delegation/draft-luna-eagf-agent-delegation-semantics-04.md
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
| Error en las referencias `EAGF-SPEC` / `EAGF-IMPL` | Están declaradas a mano en el front matter | Es el único bloque manual; ajusta la indentación de las seis líneas |
| Referencia `I-D.*` no encontrada | Author Tools no pudo resolverla en el datatracker | Añade la entrada completa bajo `informative:` |
| Aviso sobre `area` | Es opcional en un envío individual | Bórralo |

## 2. Revisar a mano — tres cosas que ninguna herramienta comprueba

1. **REQ-8 apunta a «Status at Time of Use»**, no a un número de sección. Debe
   aparecer como referencia cruzada resuelta, no como «Section 8».
2. **Los identificadores `ECA-CONF-*` del Apéndice A existen** en WO-013. Las
   dos filas nuevas (`REQ-1 Authority is not a permission list` y
   `No aggregate reliance score`) reutilizan reglas existentes. Si alguna no
   cubre la cláusula, **quita la fila** y anótalo; no inventes un identificador.
3. **La fecha del documento coincide con el día del envío.** Hoy dice
   `2026-11-27`.

## 3. Enviar

<https://datatracker.ietf.org/submit/>

| Campo | Valor |
|---|---|
| Document name | `draft-luna-eagf-agent-delegation-semantics` |
| Revision | `04` |
| Format | el `.txt` renderizado |
| Intended status | **Informational** |
| Working group | **ninguno** — déjalo vacío |
| Authors | David Luna, `davidrlunag@gmail.com` |

Si marcas un WG por error, el borrador entra en el flujo de ese grupo en lugar
del de envío individual. Sin WG.

## 4. Después

- El anuncio en `i-d-announce` es automático. No hay que mandar nada.
- La `-03` deja de ser la revisión activa; el datatracker muestra la `-04`.
- **Entonces sí**: el correo a WIMSE, con el enlace nuevo.

## Verificación hecha antes de entregarte esto

```
782 lineas
29 anclas, sin duplicados
8 referencias cruzadas, todas resuelven
22 borradores del IETF citados = 22 declarados en el front matter
front matter: docname, title, category, ipr, date, author,
              normative, informative  -> todos presentes
```

Y el paquete de conformidad que el §7 cita está publicado y corre:

```
python -m eagf.validate_cli --selftest
29 check(s), 0 failed   |   11 ejemplos   |   schema hygiene 0
```

## Lo que cambió desde la `-03`

- Sección 7 nueva: **Implementation Experience**, con los tres huecos que
  encontró la implementación y los tres patrones que permiten *parecer*
  conforme sin serlo.
- **REQ-1**: la Autoridad es un constructo organizacional y no se satisface con
  una lista de operaciones permitidas.
- **§4**: invariante nuevo contra los scores agregados de confianza.
- **Related Work**: `draft-agentproto-context-management-architecture` y
  `draft-srivastava-agentproto-handoff-context`, con el párrafo que sitúa a
  EAGF respecto a ellos.
- Renumeración a 8/9/10/11 y la referencia de REQ-8 convertida en cruzada.
- `[EAGF-IMPL]` citado y resolviendo.
