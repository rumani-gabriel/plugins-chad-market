# Skills sueltas

Una carpeta por skill: `skills/<nombre>/SKILL.md` (más sus `references/` o `scripts/` si los tiene). Son skills que no necesitan un plugin con comandos ni wrappers.

Hoy hay una: `agent-evals` (método para armar evals y comparar configuraciones de un agente; `verified: docs`, sin probar con un modelo). El resto de las skills propias viven dentro de los plugins de `../plugins/`, y las de terceros que vale la pena mirar están listadas en `../README.md` (sin copiar).

Para sumar una:
1. Armarla desde `../blueprints/skill/SKILL.md`. El `name` del frontmatter tiene que coincidir con la carpeta y cumplir `^[a-z0-9]+(-[a-z0-9]+)*$`. Guardar en UTF-8 **sin BOM**.
2. Si es de un tercero: copiar solo lo que su licencia permite, dejar la licencia junto a la skill y anotar origen, versión o commit y fecha.
3. Sumarla a `catalog.json` con `"kind": "skill"`, `"capa": "1-skills-plugins"`, `path` y un `verified` honesto. Ojo: `install.py` todavía instala solo `kind: plugin`; una skill suelta se copia a mano.
