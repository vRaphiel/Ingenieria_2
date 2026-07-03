# T4 Fuzzing — Setup y Guía de Ejecución

> Entorno verificado: Python 3.12.3.

Este documento describe los prerequisitos del sistema, cómo preparar el entorno virtual, instalar dependencias y ejecutar los tests. También incluye solución de problemas frecuentes (especialmente para paquetes nativos como `pycairo` y `pygraphviz`).

---

## Requisitos del sistema

IMPORTANTE: NO USAR WSL EN WINDOWS. NADA DE ESTE TALLER FUNCIONO EN WINDOWS A PARTIR DEL EJERCICIO 3.

En Debian/Ubuntu, instala estas dependencias del sistema (requiere privilegios):

```bash
sudo apt-get update -y
sudo apt-get install -y \
  libcairo2-dev \
  libgraphviz-dev \
  graphviz \
  pkg-config \
  build-essential \
  python3-dev \
  python3-venv \
  git
```

Equivalentes en otras distros:
- Fedora/RHEL: `dnf install cairo-devel graphviz-devel graphviz pkg-config @development-tools python3-devel python3-virtualenv git`
- Arch: `pacman -S cairo graphviz pkgconf base-devel python python-virtualenv git`

---

## Configuración del entorno

Desde la raíz del repo (`t4-fuzzing/`):

```bash
# 1) Crear y activar entorno virtual (si no existe)
python3 -m venv venv
source ./venv/bin/activate

# 2) Actualizar herramientas de build
pip install --upgrade pip setuptools wheel

# 3) Instalar dependencias de Python
pip install -r requirements.txt
```

Notas:
- La instalación puede compilar paquetes nativos (p. ej., `pycairo`, `pygraphviz`). Asegúrate de tener instaladas las librerías del sistema listadas arriba.
- La descarga de `z3-solver` y `scipy` puede tardar.

---

## Ejecutar la suite de tests

```bash
source ./venv/bin/activate
bash ./run_tests.sh
```

## Solución de problemas (FAQ)

- Error al compilar `pycairo` tipo "Dependency cairo not found" o fallo en Meson:
  - Instala `libcairo2-dev` y `pkg-config` (ver sección de Requisitos del sistema).

- Error al compilar `pygraphviz` (no encuentra Graphviz/headers):
  - Instala `libgraphviz-dev` y `graphviz`.

- No tengo permisos para `apt-get`/instalación del sistema:
  - Solicita privilegios o usa la infraestructura con permisos. Alternativamente, usa un contenedor Docker con las dependencias del sistema preinstaladas.

- Pip antiguo o problemas de build aislado:
  - Ejecuta `pip install --upgrade pip setuptools wheel` antes de instalar `requirements.txt`.

---

## Comandos que usamos para dejar el entorno funcionando

Ejecutados con privilegios (por ti, en tu infraestructura):
```bash
sudo apt-get update -y
sudo apt-get install -y libcairo2-dev libgraphviz-dev graphviz pkg-config build-essential python3-dev
```

Ejecutados dentro del venv del proyecto:
```bash
source ./venv/bin/activate
python --version             # referencia: 3.12.3
pip --version                # referencia: 25.2
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
bash ./run_tests.sh
```

Resultado: instalación completada y tests 18/18 OK.

---

## Estructura del proyecto

```
.
├── requirements.txt
├── run_tests.sh
├── src/
│   ├── crashme.py
│   ├── get_source_lines.py
│   ├── magic_fuzzer.py
│   ├── mutation_utils.py
│   ├── my_parser.py
│   └── roulette_input_selector.py
└── test/
    ├── test_crashme.py
    ├── test_ejercicio_4.py
    ├── test_ejercicio_5.py
    ├── test_magic_fuzzer.py
    ├── test_mutation_utils.py
    └── test_roulette_input_selector.py
```

---

## Notas
- Si cambias de versión de Python, recrea el `venv` y reinstala dependencias.
- Para entornos CI/CD, instala las dependencias del sistema antes de `pip install -r requirements.txt`.
- Si necesitas aislamiento total, considera usar un contenedor con las dependencias del sistema incluidas.

---

## Contacto
Contactenos a nosotros para ver como resolver. Intentamos desde el comentario del campus hasta abrir post en stack overflow y nada. En las maquinas del labo no fue probado, fue probado en computadora personal.