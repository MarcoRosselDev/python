# Declaracion de variables

```python
name = 'marco'
age = 33
```
## siguiendo las reglas de nombrado de variables

* solo pueden comenzar con letras o ( _ ) underscore.
* pueden contener letras minuculas, mayusculas, numeros y underscore = a-z A-Z 0-9 _
* las variables son case-sensitive: age != Age != AGE
* no pueden ser una de las palabras reservadas como return, if, else, def, class, etc.

Si cometes uno de estos errores, o le agregas un espacio por ejemplo, resiviras un   
error de tipo Sintactico (SyntaxErro):

~~~python
user age = 25
     ^^^
SyntaxError: invalid syntax

or

5variable_name = 5
^
SyntaxError: invalid decimal literal
~~~

## Seguir las convenciones al nombrar variables
* los nombres se escriben en minusculas separados por underscores,   
    esto se le conose como snake case o (notacion de serpiente).   
    por ejemplo:

    ```py
    my_variable_name = 'freeCodeCamp'
    ```
* deberas seguir nombres descriptivos como user_name y no un
* evitar el uso de nombres de una letra como x, se ven bastante pero se deben evitar   
    por que no refieren ningun significado

## Comentarios
una linea # 

# Data Types en python

# Float this is wrong, it's BigInt
Number
Symbol
String
Null
Undefined
boolean