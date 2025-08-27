# ¿Qué es una API?

Una **API** (Application Programming Interface, o **Interfaz de Programación de Aplicaciones**)  
es como un **puente** que permite que dos programas o sistemas diferentes se comuniquen entre sí.  

Imagina una API como el **mesero en un restaurante**:  
- Tú (el usuario) lees el menú y decides qué pedir.  
- El mesero (la API) lleva tu pedido a la cocina.  
- La cocina (el sistema) prepara la comida.  
- El mesero (la API) te trae la comida lista.  

Tú no entras a la cocina ni sabes cómo preparan la comida, solo pides lo que necesitas y recibes el resultado.

---

## Ejemplo simple

- **Sin API:** Si quieres información del clima, tendrías que visitar la página web, buscar tu ciudad y leer el resultado.  
- **Con API:** Un programa puede pedir directamente *“Dame el clima de Chihuahua”* y la API responde algo como:  

```json
{
  "ciudad": "Bogotá",
  "temperatura": "27°C",
  "condición": "Soleado"
}
```
## ¿Para qué sirve una API?

1. **Conectar aplicaciones** → Por ejemplo, cuando una app de viajes usa Google Maps para mostrarte la ruta.  
2. **Automatizar tareas** → Un programa puede pedir datos a otro sin intervención humana.  
3. **Compartir información** → Empresas ofrecen APIs para que otros usen sus datos o servicios.  

---

✅ **En resumen:**  
Una **API** es un **intermediario** que permite que programas hablen entre sí de manera rápida, organizada y segura, sin que tú veas lo que pasa detrás de escena.

# Fundamentos del lenguaje Python

## 1) Variables y tipos básicos

Python es **tipado dinámico**: el tipo se infiere del valor asignado y puede cambiar al reasignar.

```python
nombre = "Ana"     # str
edad = 25          # int
altura = 1.68      # float
es_estudiante = True  # bool
nada = None        # NoneType
```

### Nombres válidos y estilo
- Empiezan por **letra** o **_**; pueden contener números y guiones bajos.
- **Sensible a mayúsculas**: `edad` ≠ `Edad`.
- Estilo recomendado: `snake_case` (ej. `peso_actual`). Para constantes: `MAYUSCULAS`.

### Inspección rápida
```python
print(type(nombre))   # <class 'str'>
print(type(altura))   # <class 'float'>
```

### Conversión de tipos (casting)
```python
int("42")      # 42
float("3.14")  # 3.14
str(123)       # "123"
bool([])       # False  (colecciones vacías son False)
```

**Truthy / Falsy comunes**
- `False`, `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `None` → **False**
- Todo lo demás → **True**


---

## 2) Asignación, desempaquetado y swap

```python
a, b = 3, 5           # desempaquetado
a, b = b, a           # swap sin variable temporal
x = y = 0             # asignación múltiple (ambas referencias a 0)
total = 0
total += 5            # asignación compuesta: total = total + 5
```


---

## 3) Operadores aritméticos

| Operador | Descripción        | Ejemplo          | Resultado |
|---------:|--------------------|------------------|-----------|
| `+`      | Suma               | `3 + 2`          | `5`       |
| `-`      | Resta              | `5 - 1`          | `4`       |
| `*`      | Multiplicación     | `4 * 2`          | `8`       |
| `/`      | División **real**  | `5 / 2`          | `2.5`     |
| `//`     | División entera    | `5 // 2`         | `2`       |
| `%`      | Módulo (residuo)   | `5 % 2`          | `1`       |
| `**`     | Potencia           | `3 ** 2`         | `9`       |

> Notas: `5 / 2` siempre devuelve `float`. Usa `//` si necesitas cociente entero.

**Ejemplo IMC**
```python
peso = 60        # kg
altura = 1.65    # m
imc = peso / (altura ** 2)
print(f"IMC = {imc:.2f}")
```


---

## 4) Operadores relacionales y lógicos

**Relacionales:** `==`, `!=`, `<`, `>`, `<=`, `>=`  
**Lógicos:** `and`, `or`, `not`

```python
edad = 20
es_adulto = edad >= 18
print(es_adulto)  # True

imc_normal = 18.5 <= imc <= 24.9   # encadenamiento de comparaciones
print("IMC normal:", imc_normal)

# Lógicos
mayor_y_sano = (edad >= 18) and imc_normal
```


---

## 5) Identidad y pertenencia

- **Identidad:** `is`, `is not` (¿misma **referencia** en memoria?). Útil para comparar con `None`.
  ```python
  valor = None
  if valor is None:
      print("Sin valor")
  ```
- **Pertenencia:** `in`, `not in`.
  ```python
  letras = ["a", "b", "c"]
  print("b" in letras)   # True
  ```

> **Ojo:** `is` **no** es lo mismo que `==`. Para strings/números usa `==` salvo que **realmente** quieras comparar identidad.


---

## 6) Precedencia y paréntesis

Orden (parcial): `**` → `* / // %` → `+ -` → comparaciones → `not` → `and` → `or`  
Cuando dudes, **usa paréntesis** para dejar clara la intención.


---

## 7) Formateo de cadenas (f-strings)

```python
nombre = "Ana"
saldo = 12345.6789
print(f"Hola, {nombre}. Saldo: {saldo:,.2f}")  # Saldo con separador de miles y 2 decimales
```


