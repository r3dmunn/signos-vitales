<div align="center">

# 🩺 Calculadora de Signos Vitales

**Cálculo de IMC y frecuencia cardíaca máxima: núcleo en C, interfaz gráfica en Python.**

![C](https://img.shields.io/badge/C-núcleo-00599C?logo=c&logoColor=white)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-informational)
![Linux](https://img.shields.io/badge/Linux-probado-FCC624?logo=linux&logoColor=black)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)

</div>

---

## 📖 Descripción

Aplicación de escritorio que calcula, a partir de la **edad**, la **altura** y el **peso** de una persona:

- **Índice de Masa Corporal (IMC)** y su clasificación.
- **Frecuencia cardíaca máxima** estimada.

La lógica de cálculo está escrita en **C** y compilada como una **biblioteca compartida** (`libcalc.so`). La interfaz gráfica está hecha en **Python con Tkinter** y se comunica con la biblioteca mediante `ctypes`.

Es un proyecto de aprendizaje de Bioingeniería: practicar C, la interoperabilidad C ↔ Python y el diseño de interfaces simples.

## ✨ Características

- Cálculo del IMC con clasificación (bajo peso, peso normal, sobrepeso, obesidad).
- Cálculo de la frecuencia cardíaca máxima.
- Interfaz gráfica sencilla con campos de entrada y botón de cálculo.
- Acepta decimales con punto o con coma (`1,75` o `1.75`).
- Validación de entradas: valores no numéricos, cero o negativos muestran un mensaje de error.

## 🧮 Fórmulas utilizadas

| Cálculo | Fórmula |
|---|---|
| IMC | `peso (kg) / altura (m)²` |
| Frecuencia cardíaca máxima | `220 − edad` |

**Clasificación del IMC** (categorías de la OMS para adultos):

| IMC | Categoría |
|---|---|
| menor a 18,5 | Bajo peso |
| 18,5 a 24,9 | Peso normal |
| 25 a 29,9 | Sobrepeso |
| 30 o más | Obesidad |

## 🧰 Requisitos

- Linux con `gcc` y `make`
- Python 3
- Tkinter (en Ubuntu/Debian: `sudo apt install python3-tk`)

## 🚀 Compilación y uso

1. Cloná el repositorio:

   ```bash
   git clone https://github.com/r3dmunn/signos-vitales.git
   cd signos-vitales
   ```

2. Compilá la biblioteca de C y abrí la aplicación:

   ```bash
   make run
   ```

También podés hacerlo por pasos:

| Comando | Qué hace |
|---|---|
| `make` | Compila `src/vital-signs.c` y genera `gui/libcalc.so` |
| `make run` | Compila si hace falta y abre la interfaz |
| `make clean` | Borra la biblioteca generada |

<details>
<summary>Compilar sin <code>make</code></summary>

```bash
gcc -Wall -Wextra -shared -fPIC -Isrc -o gui/libcalc.so src/vital-signs.c
python3 gui/app.py
```

</details>

> `app.py` busca `libcalc.so` en su misma carpeta (`gui/`), así que se puede ejecutar desde cualquier directorio.

## 🖥️ Cómo se usa

1. Ingresá tu edad en años.
2. Ingresá tu altura en metros (por ejemplo `1.75`).
3. Ingresá tu peso en kilogramos (por ejemplo `70`).
4. Presioná **Calcular**.

Ejemplo de resultado:

```
IMC: 22.9 (Peso normal)
Frecuencia máxima: 200 lpm
```

## 🗂️ Estructura del proyecto

```
.
├── gui/
│   └── app.py          # Interfaz gráfica (Python + Tkinter) y enlace con C vía ctypes
├── src/
│   ├── vital-signs.c   # Lógica de cálculo en C
│   └── vital-signs.h   # Prototipos de las funciones
├── .gitignore
├── LICENSE
├── Makefile
└── README.md
```

`gui/libcalc.so` se genera al compilar y no se incluye en el repositorio.

## 🔌 Cómo se conectan C y Python

Las funciones de C expuestas a Python son:

```c
float calcular_imc(float peso, float altura);
int   frecuencia_maxima(int edad);
char *clasificar_imc(float imc);
```

En `app.py` se cargan con `ctypes`, declarando tipos de argumentos y de retorno:

```python
lib = ctypes.CDLL(ruta)
lib.calcular_imc.argtypes = [ctypes.c_float, ctypes.c_float]
lib.calcular_imc.restype = ctypes.c_float
lib.clasificar_imc.restype = ctypes.c_char_p   # devuelve bytes → .decode()
```

## 🔭 Posibles mejoras

- [ ] Agregar presión arterial con su clasificación.
- [ ] Soporte para unidades imperiales.
- [ ] Guardar un historial de mediciones.
- [ ] Tests automáticos de las funciones en C.

## ⚠️ Aviso

Este proyecto es **educativo**. Los resultados son estimaciones generales y **no reemplazan una evaluación médica**. La fórmula `220 − edad` es una aproximación y puede variar según la persona.

## 📄 Licencia

Distribuido bajo la licencia **MIT**. Ver el archivo [LICENSE](LICENSE) para más información.

## 👤 Autor

Hecho por **[@r3dmunn](https://github.com/r3dmunn)**, estudiante de Bioingeniería (UBA).
