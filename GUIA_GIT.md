# Proyecto Fenómenos de Transporte · Grupo 7 — Guía para comenzar

Esta guía explica paso a paso cómo instalar VS Code, conectarlo con GitHub y trabajar en el proyecto de **adsorción de CO₂** (IIQ2003), **casi todo desde la interfaz visual**. La terminal se usa solo para instalar las librerías y correr el código, con dos comandos.

---

## 1. Descargar e instalar VS Code

1. Entra a [https://code.visualstudio.com](https://code.visualstudio.com)
2. Haz clic en **Download** (detecta tu sistema operativo automáticamente)
3. Abre el instalador descargado y sigue los pasos (siguiente, siguiente, instalar)
4. Una vez instalado, abre VS Code

---

## 2. Instalar Git

Git es la herramienta interna que necesita VS Code para conectarse con GitHub. No lo vas a usar directamente, pero debe estar instalado.

- **Windows:** Descárgalo desde [https://git-scm.com/download/win](https://git-scm.com/download/win) e instálalo con todas las opciones por defecto (solo siguiente, siguiente, instalar)
- **Mac:** Abre la aplicación **Terminal** (búscala en Spotlight con Cmd+Espacio) y escribe `git --version`. Si no está instalado, aparecerá un botón para instalarlo automáticamente
- **Linux:** Abre la terminal y ejecuta `sudo apt install git`

> Luego de instalar Git, **cierra y vuelve a abrir VS Code**.

---

## 3. Instalar Python y las extensiones de VS Code

**Python** (el proyecto debe estar en Python según el enunciado):
- Descárgalo desde [https://www.python.org/downloads](https://www.python.org/downloads) e instálalo.
- **Windows:** en la primera pantalla del instalador marca la casilla **"Add python.exe to PATH"** antes de hacer clic en Install.

**Extensiones de VS Code:**
1. Haz clic en el ícono de **Extensiones** en la barra lateral izquierda (parece 4 cuadrados)
2. Busca e instala **`Python`** (la oficial de Microsoft)
3. Busca e instala **`GitHub Pull Requests`** (la oficial de GitHub), que permite iniciar sesión en GitHub desde VS Code

---

## 4. Iniciar sesión en GitHub desde VS Code

1. Haz clic en el ícono de **persona** en la esquina inferior izquierda de VS Code
2. Selecciona **Iniciar sesión en GitHub**
3. Se abrirá el navegador pidiéndote autorización → haz clic en **Authorize Visual-Studio-Code**
4. Vuelve a VS Code, ya quedas conectado

> Antes de esto, asegúrate de haber **aceptado la invitación** al repositorio que te llegó por correo. Si no, no vas a poder subir cambios.

---

## 5. Clonar el proyecto en tu computador

Clonar significa descargar el proyecto de GitHub a tu PC. Solo se hace una vez.

1. En VS Code, abre el menú **Ver → Paleta de comandos** (o presiona **Ctrl+Shift+P** en Windows / **Cmd+Shift+P** en Mac)
2. Escribe `Git: Clone` y selecciónalo
3. Pega esta URL del repositorio:
   ```
   https://github.com/[usuario]/[nombre-del-repositorio].git
   ```
4. Elige la carpeta de tu computador donde quieres guardar el proyecto (por ejemplo, Documentos)
5. Haz clic en **Open** cuando VS Code te pregunte si quieres abrir el repositorio clonado

El proyecto ya está en tu computador y abierto en VS Code.

---

## 6. Instalar las librerías y correr el modelo

Solo la primera vez, instala las librerías del proyecto (numpy, scipy, matplotlib):

1. En VS Code abre el menú **Terminal → Nueva terminal**
2. Escribe y presiona Enter:
   ```
   pip install -r requirements.txt
   ```
   (en Mac, si no funciona, usa `pip3` en vez de `pip`)

Para **correr el modelo**, abre `main.py` y haz clic en el botón **▶ (Run)** arriba a la derecha.
Se imprimirán la validación y la tabla de independencia de grilla, y los gráficos se guardarán en la carpeta `figuras/`.

**Archivos del proyecto:**

| Archivo | Qué contiene |
|---|---|
| `parametros.py` | Parámetros físicos (con nombre y unidad) |
| `modelo.py` | Ecuaciones del modelo y solver numérico |
| `utils.py` | Gráficos e independencia de grilla |
| `main.py` | Corre todo |
| `README.md` | Documentación del proyecto (se evalúa) |

---

## 7. Hacer Pull (bajar los cambios del grupo)

**Antes de empezar a trabajar siempre haz Pull** para asegurarte de tener la versión más reciente.

1. En la barra lateral izquierda, haz clic en el ícono de **Control de código fuente** (parece un diagrama con 3 círculos conectados)
2. Haz clic en los **tres puntos (...)** que aparecen arriba del panel
3. Selecciona **Pull**

Eso descarga automáticamente los cambios que otros integrantes subieron.

---

## 8. Hacer Push (subir tus cambios)

Cuando termines de trabajar y quieras guardar tus cambios en GitHub:

**Paso 1 — Preparar los archivos modificados**
1. Ve al ícono de **Control de código fuente** en la barra lateral izquierda
2. Vas a ver una lista de archivos que modificaste bajo **Cambios**
3. Haz clic en el **+** que aparece al lado de cada archivo para agregarlo (o haz clic en el **+** al lado de "Cambios" para agregar todos a la vez)

**Paso 2 — Escribir un mensaje y hacer Commit**
1. En el cuadro de texto que dice **Mensaje** (arriba del panel), escribe una descripción breve de lo que hiciste
   - Ejemplo: `Agrego parámetros de la zeolita 13X`
2. Haz clic en el botón azul **Confirmar** (o Commit)

**Paso 3 — Subir a GitHub (Push)**
1. Después del commit, haz clic en los **tres puntos (...)** nuevamente
2. Selecciona **Push**

Los cambios ya están en GitHub y el resto del grupo puede verlos.

> **Importante:** cada integrante debe subir sus propios cambios desde su cuenta. El enunciado evalúa el trabajo colaborativo y la trazabilidad, y el historial de GitHub muestra quién aportó qué.

---

## Flujo de trabajo recomendado

Cada vez que vayas a trabajar, sigue este orden:

```
1. Pull      ← Bajar los cambios del grupo
2. Trabajar  ← Hacer tus cambios en el código o el README
3. + (Agregar archivos)  ← Marcar qué cambios subir
4. Commit    ← Guardar con un mensaje descriptivo
5. Push      ← Subir a GitHub
```

Todo desde el panel de **Control de código fuente** en VS Code.

Para evitar conflictos, **repártanse los archivos**: que dos personas no editen el mismo archivo al mismo tiempo.

---

## Problemas comunes

**No aparece el botón de Push o Pull**
Asegúrate de haber iniciado sesión en GitHub (paso 4), de tener Git instalado (paso 2) y de haber aceptado la invitación al repositorio.

**`pip` no se reconoce como comando**
Python no quedó en el PATH. Reinstálalo marcando **"Add python.exe to PATH"** (Windows) o usa `pip3` (Mac).

**Aparece un aviso de "conflicto"**
No hagas nada y avísale a [nombre] para resolverlo juntos.

---

Cualquier duda, escribir al grupo.
