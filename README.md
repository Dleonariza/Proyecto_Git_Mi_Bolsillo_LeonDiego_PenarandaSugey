# Comandos Git – Proyecto MiBolsillo

Estudiante A = Diego León (Integrador/a) · Estudiante B = Sugey Peñaranda (Colaborador/a).
Nombre del repo: `Proyecto_Mi_Bolsillo_LeonDiego_PenarandaSugey` (público).

## Configuración (ambos, una sola vez)

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu_correo@ejemplo.com"
git config --global --list
```
### Integrador
![Captura 0 – Configuración integrador](Imagenes/A_configuracion_inicial.png)

### Colaboradora
![Captura 0 – Configuración integrador](Imagenes/B_configuracion.png)

## 1. Estudiante A – Repositorio base

```bash
mkdir Proyecto_Git_Mi_Bolsillo_LeonDiego_PenarandaSugey && cd Proyecto_Git_Mi_Bolsillo_LeonDiego_PenarandaSugey
git init
git branch -m main
```
![Captura 1.1 – Inicializar repositorio](Imagenes/A_inicializar_proyecto_git.png)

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

![Captura 1.2 – Primer commit y push](Imagenes/A_commit_inicial.png)

En GitHub: Settings → Collaborators → Add people (agregar a colaboradora).

![Captura 1.3 – Colaborador agregado en GitHub](Imagenes/A_agregar%20colaborador.png)

## 2. Estudiante B – Clonar
```bash
git clone https://github.com/Dleonariza/Proyecto_Mi_Bolsillo_LeonDiego_PenarandaSugey.git
cd Proyecto_Mi_Bolsillo_LeonDiego_PenarandaSugey
```

![Captura 2 – Clonar repositorio](Imagenes/B_clonar.png)

## 3. Ramas de funcionalidad

**Estudiante A**
```bash
git checkout -b feature/registrar-gasto

git add .
git commit -m "feat: ✨ Se crea la funcionalidad de registrar gasto"
git checkout main
git merge --no-ff feature/registrar-gasto -m "merge: unir feature/registrar-gasto a main"
git branch -d feature/registrar-gasto
git push origin main
```
![Captura 3.1 – Rama feature/registrar-gasto (A)](Imagenes/A_creacion%20rama%20registrar%20gasto.png)

**Estudiante B**
```bash
git checkout -b feature/listar-total
git add .
git commit -m "feat: ✨ Se crea la funcionalidad de listar_total"
git checkout main
git push origin main
```

![Captura 3.2 – Rama feature/listar-total (B)](Imagenes/B_crea%20rama%20listar_total.png)

## 4. Unir a main (merge)

Unión feature/registrar-gasto a main:

```bash
git checkout main
git pull origin main
git merge feature/registrar-gasto
git push origin main
```

![Captura 3.1 – Rama feature/registrar-gasto (A)](Imagenes/A_merge_registrar_gasto_a_main.png)
![Captura 3.1.1 – Eliminar rama feature/registrar-gasto (A)](Imagenes/A_eliminar_rama_registrar_gasto.png)
![Captura 3.1.2 – Push main luego de merge feature/registrar-gasto (A)](Imagenes/A_push_main_luego_de_merge_rama_registrar_gasto.png)

Unión feature/listar_total a main:

```bash
git checkout main
git pull origin main
git merge --no-ff feature/listar_total -m "merge: unir feature/listar_total a main"
git push origin main
```
![Captura 3.1.3 – Rama feature/listar-total (B)](Imagenes/B_Merge%20listar_total.png)