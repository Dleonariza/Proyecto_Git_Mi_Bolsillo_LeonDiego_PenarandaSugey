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
```

```bash
git add .
git commit -m "feat: 🎉 Estructura base con main, menu, readme con las configuraciones y .gitignore"
git push origin main
```

![Captura 1.2 – Primer commit y push](Imagenes/A_commit_inicial.png)
