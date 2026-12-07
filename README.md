# COMANDOS GIT – Proyecto MiBolsillo

Estudiante A = Diego Fernando León Ariza (Integrador/a) · Estudiante B = Sugey Nathalia Peñaranda Galvis (Colaborador/a).
Nombre del repo: `Proyecto_Mi_Bolsillo_LeonDiego_PenarandaSugey` (público).

Link del repo: [Github](https://github.com/Dleonariza/Proyecto_Git_Mi_Bolsillo_LeonDiego_PenarandaSugey.git "Ir a Github")

## RESUMEN DEL PROYECTO

**MiBolsillo** es una aplicación de consola en Python para el control de gastos del Fondo de Empleados Unidos. Desde un menú permite registrar gastos (descripción, categoría y valor), listarlos y ver la cantidad y el total gastado. Los datos se guardan en un archivo `gastos.json`.

El proyecto se desarrolló entre dos estudiantes como práctica de trabajo colaborativo con Git y GitHub: ramas por funcionalidad, merge, resolución de conflictos, revert y sincronización con el repositorio remoto. Este README documenta los comandos usados en cada paso.

## APORTES DE CADA INTEGRANTE

### ESTUDIANTE A – DIEGO FERNANDO LEÓN ARIZA (Integrador)
- Creó el repositorio base: estructura inicial, `main.py`, `README.md` y `.gitignore`, y el primer push.
- Desarrolló el módulo de datos (`datos.py`) y la funcionalidad de **registrar gasto**.
- Creó el **menú** y lo conectó con las funcionalidades; movió la inicialización del archivo de datos de `main.py` a `datos.py`.
- Resolvió problemas de imports, agregó `gastos.json` al `.gitignore` y corrigió el conflicto de claves al listar gastos y totales.
- Participó en el conflicto de merge de `listar_total` (cambio a `float`), y realizó el **revert** del commit `d5db1b0`.
- Documentó en el README la configuración, el repositorio base, el merge, el conflicto y el revert.

### ESTUDIANTE B – SUGEY NATHALIA PEÑARANDA GALVIS (Colaboradora)
- Clonó el repositorio y documentó el proceso.
- Desarrolló las funcionalidades **listar total** (`listar_total.py`) y **listar gastos** (`listar_gastos.py`), conectándola al menú.
- Realizó refactors en `listar_total` (mejora del return y cambio del signo del total) que originaron el conflicto de merge.
- Agregó la validación del campo de valor y corrigió la función `pedir_texto` en `registrar_gasto` (rama `fix/validar-valor`).
- Documentó en el README el clonado, las ramas y las capturas del proceso.

## CONFIGURACIÓN

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"
git config --global --list
```
### INTEGRADOR
![Captura 0 – Configuración integrador](Imagenes/A_configuracion_inicial.png)

### COLABORADORA
![Captura 1 – Configuración integrador](Imagenes/B_configuracion.png)

## 1. ESTUDIANTE A – REPOSITORIO BASE

```bash
mkdir Proyecto_Git_Mi_Bolsillo_LeonDiego_PenarandaSugey && cd Proyecto_Git_Mi_Bolsillo_LeonDiego_PenarandaSugey
git init
git branch -m main
```
![Captura 2 – Inicializar repositorio](Imagenes/A_inicializar_proyecto_git.png)

Crear `main.py` (menú), `README.md` y `.gitignore`. Contenido mínimo del `.gitignore`:

```
__pycache__/
venv/
.venv/
.env
*.tmp
gastos.json
```

```bash
git add .
git commit -m "feat: 🎉 Estructura base con main, menu, readme con las configuraciones y .gitignore"
git push origin main
```

![Captura 3 – Primer commit y push](Imagenes/A_commit_inicial.png)

En GitHub: Settings → Collaborators → Add people (agregar a colaboradora).

![Captura 4 – Colaborador agregado en GitHub](Imagenes/A_agregar%20colaborador.png)

## 2. ESTUDIANTE B – CLONAR
```bash
git clone https://github.com/Dleonariza/Proyecto_Mi_Bolsillo_LeonDiego_PenarandaSugey.git
cd Proyecto_Mi_Bolsillo_LeonDiego_PenarandaSugey
```

![Captura 5 – Clonar repositorio](Imagenes/B_clonar.png)

## 3. RAMAS DE FUNCIONALIDAD

**ESTUDIANTE A**
```bash
git checkout -b feature/registrar-gasto

git add .
git commit -m "feat: ✨ Se crea la funcionalidad de registrar gasto"
git checkout main
git merge --no-ff feature/registrar-gasto -m "merge: unir feature/registrar-gasto a main"
git branch -d feature/registrar-gasto
git push origin main
```
![Captura 6 – Rama feature/registrar-gasto (A)](Imagenes/A_creacion%20rama%20registrar%20gasto.png)

**ESTUDIANTE B**
```bash
git checkout -b feature/listar-total
git add .
git commit -m "feat: ✨ Se crea la funcionalidad de listar_total"
git checkout main
git push origin main
```

![Captura 7 – Rama feature/listar-total (B)](Imagenes/B_crea%20rama%20listar_total.png)

## 4. UNIR A MAIN (merge)

Unión feature/registrar-gasto a main:

```bash
git checkout main
git pull origin main
git merge feature/registrar-gasto
git push origin main
```

![Captura 8 – Rama feature/registrar-gasto (A)](Imagenes/A_merge_registrar_gasto_a_main.png)
![Captura 9 – Eliminar rama feature/registrar-gasto (A)](Imagenes/A_eliminar_rama_registrar_gasto.png)
![Captura 10 – Push main luego de merge feature/registrar-gasto (A)](Imagenes/A_push_main_luego_de_merge_rama_registrar_gasto.png)

Unión feature/listar_total a main:

```bash
git checkout main
git pull origin main
git merge --no-ff feature/listar_total -m "merge: unir feature/listar_total a main"
git push origin main
```
![Captura 11 – Rama feature/listar-total (B)](Imagenes/B_Merge%20listar_total.png)

## 5. Conflicto de merge
**INTEGRANTE A**

```bash
git checkout -b feature/total-float
git fetch origin
```
![Captura 12 – Rama feature/total-float (A)](Imagenes/A_creacion_rama_total_float.png)
![Captura 13 – git fetch origin (A)](Imagenes/A_git_fetch_origin.png)

#### Cambio realizado por integrante A
![Captura 14 – merge de rama integrante B a rama de integrante A (A)](Imagenes/A_cambio_realizado_por_A_para_conflicto.png)


**INTEGRANTE B**
```bash
git checkout -b feature/total-resta
```
![Captura 15 – Rama feature/total-resta (B)](Imagenes/B_git%20checkout%20-b%20total-resta.png)


#### CAMBIO REALIZADO POR INTEGRANTE B
![Captura 16 – cambio de total en función (B)](Imagenes/B_cambio%20realizado%20por%20b.png)

### MERGE DEL CONFLICTO

```bash
git merge --no-ff origin/feature/total-resta -m "merge: unir rama feature/total-resta"
```
![Captura 17 – merge de rama integrante B a rama de integrante A (A)](Imagenes/A_merge_con_conflicto.png)

![Captura 18 – conflicto](Imagenes/conflicto%20de%20git.png)

```
# CONFLICT (content): Merge conflict in Modules/listar_total.py y elegir Current / Incoming / Both
```
#### EXPLICACIÓN DE SOLUCIÓN DE CONFLICTO
Se selecciona Current porque el primer cambio fue el de cambiar el signo + que tenia la variable total, al signo negativo. El current change traía una conversión en float a gasto["Valor"] -> float(gasto["Valor"]) que es un valor aceptable para la operación de total que suma todos valores de cada gasto.
No se selecciona accept incoming change porque el total no puede restar lo que ya tiene para esta funcionalidad.
Both accept changes no se selecciona porque la funcionalidad requiere sumar (+) para que dé el resultado esperado y no se requieren ambos cambios a la vez.


```bash
git commit -m "refactor: 🔀 Solución a conflicto por merge"
git checkout main
git merge --no-ff feature/total-float -m
git push origin main
```
![Captura 19 – luego de conflicto](Imagenes/Luego_de_conflicto.png)


## 6. SINCRONIZAR

```bash
git pull origin main
git push origin main
```
**INTEGRANTE A**
![Captura 20 – Sincronización](Imagenes/A_pull%20origin.png)
![Captura 21 – Sincronización](Imagenes/A_primer_push.png)

**INTEGRANTE B**
![Captura 22 – Sincronización](Imagenes/B_git%20pull%20origin%20main.png)
![Captura 23 – Sincronización](Imagenes/B_git%20push%20origin%20main.png)

## 7. Revertir un cambio

```bash
git revert d5db1b0
# editar: cambiar float(gasto["Valor"]) por gasto["Valor"]
git add .
git commit -m "Revert "refactor: :recycle: Se convierte el valor a float al sumar el total"
git push origin main
```

![Captura 24 – Revertir commit](Imagenes/revert.png)
![Captura 25 – Revertir commit](Imagenes/reverting.png)


## 8. CORRECIÓN DE VALIDACIÓN  
```bash
git checkout main
git pull origin main
git checkout -b fix/validar-valor
git add .
git commit -m "fix: 🩹 Se agrega validación al campo de valor"
git checkout main
git merge --no-ff fix/validar_valor -m "merge: union de fix/validar_valor a main"
git push origin main
```

![Captura 26 – Corrección de validación](Imagenes/b_Git%20checkout%20-b%20fixvalidar_valor.png)
![Captura 27 – Corrección de validación](Imagenes/B_git%20merge%20y%20origin%20main.png)

## 9. Eliminar ramas unidas

```bash
# local
git branch -d feature/registrar-gasto
git branch -d feature/listar-total
git branch -d fix/validar-valor
```
![Captura 28 – Ramas eliminadas](Imagenes/A_eliminar_rama_registrar_gasto.png)

![Captura 29 – Ramas eliminadas](Imagenes/B_Eliminar%20rama%20listar_total.png)
![Captura 30 – Ramas eliminadas](Imagenes/B_Se%20elimina%20rama%20fixvalidar_valor.png)

## 10. RESUMEN DE COMANDOS UTILIZADOS

| Comando | Explicación |
|---|---|
| `git config --global user.name "Tu Nombre"` | Define el nombre del autor de los commits para todos los repositorios. |
| `git config --global user.email "tu_correo@ejemplo.com"` | Define el correo del autor de los commits. |
| `git config --global --list` | Muestra la configuración global de Git. |
| `mkdir <carpeta> && cd <carpeta>` | Crea la carpeta del proyecto y entra en ella. |
| `git init` | Inicializa un repositorio Git en la carpeta actual. |
| `git branch -m main` | Renombra la rama actual a `main`. |
| `git add .` | Agrega todos los cambios al área de preparación (staging). |
| `git commit -m "mensaje"` | Guarda los cambios preparados como un commit con ese mensaje. |
| `git push origin main` | Sube los commits de la rama `main` al repositorio remoto. |
| `git clone <url>` | Copia un repositorio remoto a la máquina local. |
| `git checkout -b <rama>` | Crea una rama nueva y cambia a ella. |
| `git checkout <rama>` | Cambia a una rama existente. |
| `git merge <rama>` | Une la rama indicada a la rama actual. |
| `git merge --no-ff <rama> -m "mensaje"` | Une la rama creando siempre un commit de merge, aunque pudiera hacerse fast-forward. |
| `git branch -d <rama>` | Elimina una rama local que ya fue unida. |
| `git pull origin main` | Descarga los cambios de `main` del remoto y los une a la rama local. |
| `git fetch origin` | Descarga las ramas y commits del remoto sin unirlos a la rama actual. |
| `git revert <hash>` | Crea un commit nuevo que deshace los cambios de un commit anterior, sin borrar el historial. |
| `git status` | Muestra el estado del árbol de trabajo: archivos modificados, sin seguimiento y listos para commit. |
| `git log --oneline` | Lista el historial de commits en una línea por commit (hash corto y mensaje). |
| `git branch` | Lista las ramas locales y marca con `*` la rama actual. |
| `git revert <hash>` | Crea un commit nuevo que aplica el cambio inverso. |
