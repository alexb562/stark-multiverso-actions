# Operación Multiverso — STARK-CI

## 1. Datos del proyecto

- **Alumno:** Alex Baier
- **Fecha:** 02 Diciembre 2026
- **Sistema Operativo** Ubuntu 26


## 2. Objetivo

Aprender a utilizar GitHub Actions para comprobar automáticamente un proyecto de Python mediante pruebas unitarias, detectar errores antes de fusionar ramas y generar informes descargables.

## 3. Estructura del proyecto

```text
stark-multiverso-actions/
├── .github/
│   └── workflows/
│       └── stark-ci.yml
├── heroes/
│   └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_multiverso.py
├── multiverso.py
├── generar_informe.py
├── README.md
└── .gitignore
```
- Los archivos init de python sirven para inicializar las carpetas como paquetes. 
- multiverso.py - el script principal de automatización
- workflows - contiene el .yml de automatización 

[Script de Python](multiverso.py)

- Contiene un diccionario de universos con sus héroes y cuatro funciones para consultar y modificar sus datos
```python
python3 multiverso.py
```
```
=== SISTEMA STARK MULTIVERSO ===
Tierra-616: 3 héroes
Tierra-838: 2 héroes
Tierra-199999: 2 héroes
```

En gitignore:
```
__pycache__/
*.pyc
.venv/
venv/
.pytest_cache/
```

Readme inicial

[README](README.md)

Hacemos el commit
```sh
git add .
git commit -m "Inicio del proyecto STARK Multiverso"
```

![alt text](img/repoGithub.png)

## 4. Pruebas unitarias

[El primer test](tests/test_multiverso.py)

**Comando utilizado:**

```bash
python3 -m unittest discover -s tests -v
```
```
test_agregar_heroe (test_multiverso.TestMultiverso.test_agregar_heroe) ... ok
test_contar_heroes (test_multiverso.TestMultiverso.test_contar_heroes) ... ok
test_evitar_duplicados (test_multiverso.TestMultiverso.test_evitar_duplicados) ... ok
test_obtener_heroes (test_multiverso.TestMultiverso.test_obtener_heroes) ... ok
test_universo_inexistente (test_multiverso.TestMultiverso.test_universo_inexistente) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```
- Una prueba unitaria comprobar si una función de un script funciona antes de introducirlo en un entorno más grande. 



## 5. Primer workflow: STARK-CI

**Archivo:** `.github/workflows/stark-ci.yml`

Un workflow es una automatización definida en YAML que se ejecuta en GitHub según los eventos configurados.

| Evento | Cuándo se ejecuta |
| --- | --- |
| `push` | Al publicar cambios en `main`. |
| `pull_request` | Al abrir o actualizar una PR hacia `main`. |
| `workflow_dispatch` | Al iniciarlo manualmente desde GitHub. |

[El contenido del workflow que vamos a usar](.github/workflows/stark-ci.yml)

- name - identifica la automatización
- on - determina cuándo se ejecuta
- permissions - establece los permisos mínimos del token de ejecución
- jobs - define los trabajos que va a ejecutar github
- runs-on - selecciona la máquina virtual
- steps - contiene una secuencia de operaciones
- uses - utiliza una acción predefinida

![Workflow hecho](img/workflowHecho.png)

- GitHub usa una máquina temporal Ubuntu para correr las pruebas unitarias (las que hemos definido en el .yml).

## 6. Error provocado: Ultron

- **Rama:** `feature/ultron`
- **Archivo modificado:** `multiverso.py`
- **Error introducido:** la función `contar_heroes()` devolvía un héroe adicional (`+ 1`).

```sh
def contar_heroes(universo):
    """Cuenta los héroes de un universo."""
    return len(obtener_heroes(universo)) + 1
```

```
FAIL: test_contar_heroes (test_multiverso.TestMultiverso.test_contar_heroes)
Comprueba que se cuenta el número correcto de héroes.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/alex/Projects/asir2/iaw/proyectos-git/stark-multiverso-actions/tests/test_multiverso.py", line 25, in test_contar_heroes
    self.assertEqual(contar_heroes("Tierra-616"), 3)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 4 != 3
```


**Pull Request de Ultron:**
```sh
git add .
git commit -m "Ultron modifica el contador del multiverso"
git push -u origin feature/ultron
```
Creamos un nuevo pull request en GitHub
![alt text](img/pullRequestUltron.png)

![alt text](img/pruebaFracasoUltron.png)
- La prueba unitaria ha fallido porque esperaba 3 pero la función de ultron devolvió 4

Volvemnos a introducir la función correcta y ejecutamos la prueba unitaria

```
test_agregar_heroe (test_multiverso.TestMultiverso.test_agregar_heroe)
Comprueba que se pueden añadir héroes. ... ok
test_contar_heroes (test_multiverso.TestMultiverso.test_contar_heroes)
Comprueba que se cuenta el número correcto de héroes. ... ok
test_evitar_duplicados (test_multiverso.TestMultiverso.test_evitar_duplicados)
Comprueba que no se añaden héroes repetidos. ... ok
test_obtener_heroes (test_multiverso.TestMultiverso.test_obtener_heroes)
Comprueba que se pueden consultar los héroes. ... ok
test_universo_inexistente (test_multiverso.TestMultiverso.test_universo_inexistente)
Comprueba que un universo inexistente devuelve una lista vacía. ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```
```sh
git add .
git commit -m "Corregido error introducido por Ultron"
git push
```

Volvemos al pull request y vemos con el nuevo commit se ha vuelto a ejecutar la prueba con éxito.
![alt text](img/corregidoUltron.png)

## 7. Workflow completo: tres jobs

| Job | Función |
| --- | --- |
| `validar-codigo` | Comprueba la sintaxis de Python. |
| `ejecutar-pruebas` | Ejecuta los tests unitarios. |
| `generar-informe` | Genera y publica un informe descargable. |

Creamos 

[Generador de informes](generar_informe.py)

y ejecutarlo

```python
python3 generar_informe.py
```

[Primer informe generado](informe_multiverso.txt)

Añadimos el informe a .gitignore

Actualizamos el .yml para añadir la funcionalidad de crear el informe automatizado. Las tareas no dependen entre sí.  
- needs - espera hasta que terminen las validaciones anteriores
- upload-artifact - guarda archivos generados



## 8. Ramas, Pull Requests y trabajo colaborativo

### Universo alternativo de Spider-Man

- **Rama:** `feature/universo-spiderman`
- **Cambio realizado:** añadir `Tierra-120703` con dos héroes.
- **Prueba añadida:** `test_universo_spiderman`.



![alt text](img/pullReqSpiderMan.png)

### Protección de `main`

![alt text](img/protegerRama.png)

- Creamos un conjunto de reglas de la rama para exigir un pull request y además validar el sintaxis python y las pruebas unitarias. Eso protege el flujo de trabajo, preveniendo que código defectuoso entre en el pipeline.


![alt text](img/mergeSpiderman.png)

- GitHub hace las pruebas obligatorias que hemos puesto en el ruleset. Cuándo haya terminado podemos hacer el merge.


### Misión colaborativa

| Participante | Rama | Trabajo realizado | Pull Request |
| --- | --- | --- | --- |
| A | `feature/thor` | Tierra-Asgard y tres héroes | [Enlace] |
| B | `feature/spiderman` | Tierra-Arácnida y dos héroes | [Enlace] |
| C | `feature/strange` | Tierra-Mística y tres héroes | [Enlace] |

- Ya que los compañeros están con otras tareas he simulado todo en mi propio ordenador.

#### Creación de sitios remotos
Se han creado 2 sitios remotos además de la carpeta original.
- stark-multiverso-actions - rama de thor
- stark-spiderman - rama de spiderman
- stark-strange - rama de strange

Clonación:
```sh
git clone https://github.com/alexb562/stark-multiverso-actions.git stark-spiderman
git clone https://github.com/alexb562/stark-multiverso-actions.git stark-strange
```

#### Spiderman
```sh
cd stark-spiderman
git switch -c feature/spiderman
```

Modificaciones:


en multiverso.py añadimos otra entrada en el diccionario para spiderman

```
"Tierra-Arácnida": ["Spider-Man", "Miles Morales"]
```

y en tests/test_multiverso.py: setUp() y la prueba unitaria
```py
def test_universo_aracnida(self):
    self.assertEqual(contar_heroes("Tierra-Arácnida"), 2)
```

```sh
git add .
git commit -m "Añadir Tierra-Arácnida y sus pruebas"
git push origin main
```
![alt text](img/pullRequestUniversoSpidermanRemot3e.png)

![alt text](img/comentarioEquipo.png)
- También simulamos un comentario que puede dejar un compañero sobre el código del otro

- Creamos un pull request hacia main, comprobamos las pruebas y hacemos un merge
![alt text](img/pruebasUniversoSpiderman.png)

#### Thor
Seguimos el mismo proceso como con spiderman: Creamos una nueva rama feature/thor, introducimos la nueva entrada en el diccionario, subimos los cambios y abrimos un pull request

multiverso.py:
```
"Tierra-Asgard": ["Thor", "Loki", "Valkyrie"]
```

tests/test_multiverso.py
```py
def test_universo_asgard(self):
    self.assertEqual(contar_heroes("Tierra-Asgard"), 3)
```
Incidencia: Inicialmente confundimos las carpetas y trabajamos con la rama equivocada. Comprobamos la ubicación de los cambios y los guardamos en la rama correcta del repositorio original.

![alt text](img/pullRequestthor.png)

- Han salido conflictos, entonces entramos y cambiamos las lineas afectadas (pasa cuando tenemos varias ramas con varios pull requests)
![alt text](img/resolverConflictoThor.png)

- Hacemos commits para resolver conflictos o errores y después de pruebas exitosas hacemos merge
![alt text](img/conflictosResueltosThor.png)


#### Strange
- Seguimos el mismo proceso

multiverso.py:
```
"Tierra-Mística": ["Doctor Strange", "Wong", "Scarlet Witch"]
```

tests/test_multiverso.py:
```py
def test_universo_mistico(self):
    self.assertEqual(contar_heroes("Tierra-Mística"), 3)
```
![alt text](img/pullRequestStrange.png)
![alt text](img/conflictoResueltoStrange.png)
![alt text](img/pruebasStrange.png)

- Entre los varios conflictos había también errores de sintaxis como comas faltantes etc. Se han hecho commits para arreglarlos antes de hacer las pruebas.

#### Fusiones
En la carpeta principal stark-multiverso-actions:
```
git switch main
git pull --ff-only origin main
```
Ahora tenemos todos los cambios de cada rama en main.


## 9. Reto final individual

En la rama Thor se ha planteado crear una función que crea un diccionario con cada planeta y el número de héroes dentro.

En multiverso.py:

```py
# thor - cuenta el numero de heroes en cada universo. usa len para contar, y sigue el formato diccionario[clave]. 
# Se guardan los resultados en un diccionario resultados porque es mas facil a la hora de probar las pruebas unitarias.
def contar_total_heroes_cada_universo():
    resultados = {}
    for planeta in universos:
        # usamos un bucle, coge el nombre de cada planeta y cuantos heroes estan
        resultados[planeta] = len(universos[planeta])
    return resultados
```

En tests/tests_multiverso.py:

```py
# pruebas unitarias para nuestra funcion final

    # caso normal
    def test_contar_total_heroes_cada_universo(self):
        resultado = contar_total_heroes_cada_universo()
        # comprueba si el resultado es exactamente 3
        self.assertEqual(resultado["Tierra-616"], 3)


    # caso limite - si tenemos un resultado inusual
    def test_contar_total_universo_vacio(self):
    # Añadir un universo sin héroes
        universos["Tierra Vacia"] = []
        resultado = contar_total_heroes_cada_universo()
        self.assertEqual(resultado["Tierra Vacia"], 0)


    # caso invalido - si guardamos un valor no valido como None
    def test_contar_total_datos_invalidos(self):
        universos["Tierra-Error"] = None
        with self.assertRaises(TypeError):
            resultado = contar_total_heroes_cada_universo()
```
- Hemos creado 3 pruebas: una que comprueba un caso normal (para ver si el número de héroes contados en un planeta es correcto), un caso límite (un resultado inusual, por ejemplo en un planeta vacío con 0 héroes), y un caso incorrecto (para comprobar una excepción).

```sh
git add multiverso.py tests/test_multiverso.py 
git commit -m "funcion final de thor anadido"
git push origin feature/thor
```
![alt text](img/funcionFinal.png)

- Creamos un request y dejamos que se ejecuten las pruebas. Al final hacemos un merge


## 10. Incidencias y conclusiones

| Incidencia | Causa | Solución |
| --- | --- | --- |
| Conflictos al fusionar ramas | Varios integrantes modificaron los mismos archivos (`multiverso.py` y `test_multiverso.py`). | Se resolvieron los conflictos manualmente desde GitHub, conservando los cambios necesarios. |
| Errores de sintaxis | Durante la resolución de conflictos faltaban comas y un paréntesis de cierre. | Se corrigió el código y se verificó que GitHub Actions ejecutara las pruebas correctamente. |
| Pruebas fallidas por Ultron | Se modificó intencionadamente la función `contar_heroes()` para devolver un resultado incorrecto. | Se corrigió la función y se comprobó que las pruebas volvieran a pasar. |

### Conclusiones

Este proyecto me ha ayudado mucho a entender como se desarrolla código con pruebas incrementales en un entorno real y colaborativo. En la vida real no se sube código a golpes sin comprobarlo; se usa Git para crear automatización y etapas diferentes para comprobar que código defectuoso no entre en el pipeline principal. Git es fenomenal para crear una jerarquía con protecciones: por ejemplo podemos proteger las ramas para que un junior tenga que crear un pull request para cada cambio.  


